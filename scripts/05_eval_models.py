#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ecomalign.metrics import score_prediction, summarize_scores
from ecomalign.model_client import build_client
from ecomalign.report import percent


DEFAULT_MODELS = {
    "base": "Qwen/Qwen2.5-7B-Instruct",
    "sft": "ecom_sft",
    "dpo": "ecom_dpo",
    "orpo": "ecom_orpo",
}


def load_jsonl(path: Path) -> list[dict]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_summary(path: Path, model: str, backend: str, summary: dict) -> None:
    existing = path.read_text(encoding="utf-8") if path.exists() else "# Evaluation Summary\n\n"
    existing = existing.replace("No real model evaluation has been run yet.", "").rstrip() + "\n"
    block = [
        f"## {model} ({backend})",
        "",
        f"- Backend: `{backend}`",
        f"- Count: {summary['count']}",
        f"- Format pass rate: {percent(summary['format_pass_rate'])}",
        f"- Constraint hit rate: {percent(summary['constraint_hit_rate'])}",
        f"- Evidence coverage: {percent(summary['evidence_coverage'])}",
        f"- Hallucination rate: {percent(summary['hallucination_rate'])}",
        f"- Average output chars: {summary['length_stats']['avg_chars']:.1f}",
        "",
    ]
    path.write_text(existing.rstrip() + "\n\n" + "\n".join(block), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", choices=["base", "sft", "dpo", "orpo"], required=True)
    parser.add_argument("--input", default=str(ROOT / "data" / "processed" / "eval_set.jsonl"))
    parser.add_argument("--out", required=True)
    parser.add_argument("--backend", choices=["openai", "transformers", "reference"], default="openai")
    parser.add_argument("--base-url", default="http://localhost:8000/v1")
    parser.add_argument("--model-name", default=None)
    parser.add_argument("--adapter", default=None)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--max-tokens", type=int, default=512)
    parser.add_argument("--no-summary", action="store_true", help="Do not append to reports/eval_summary.md; useful for framework/reference checks.")
    args = parser.parse_args()

    examples = load_jsonl(Path(args.input))
    if args.limit:
        examples = examples[: args.limit]
    model_name = args.model_name or DEFAULT_MODELS[args.model]
    client = build_client(
        backend=args.backend,
        model=model_name,
        examples=examples,
        base_url=args.base_url,
        adapter=args.adapter,
        max_tokens=args.max_tokens,
    )

    rows = []
    for example in examples:
        prediction = client.generate(example["prompt"])
        row = score_prediction(example, prediction)
        row["backend"] = args.backend
        row["metric_source"] = "framework_reference" if args.backend == "reference" else "model_runtime"
        row["framework_check"] = args.backend == "reference"
        rows.append(row)
    write_jsonl(Path(args.out), rows)
    summary = summarize_scores(rows)
    if not args.no_summary:
        write_summary(ROOT / "reports" / "eval_summary.md", args.model, args.backend, summary)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

