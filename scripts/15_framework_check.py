#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ecomalign.metrics import score_prediction, summarize_scores


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> None:
    input_path = ROOT / "data" / "processed" / "eval_set.jsonl"
    reports = ROOT / "reports"
    reports.mkdir(exist_ok=True)
    examples = load_jsonl(input_path)[:8]
    rows = []
    for example in examples:
        prediction = example.get("reference", "")
        row = score_prediction(example, prediction)
        row["backend"] = "reference"
        row["metric_source"] = "framework_reference"
        row["framework_check"] = True
        rows.append(row)

    summary = summarize_scores(rows)
    result = {
        "ok": bool(rows) and all("prediction" in row and "format_pass" in row for row in rows),
        "input": str(input_path.relative_to(ROOT)),
        "output": "reports/eval_framework_reference.jsonl",
        "summary": summary,
        "note": "Reference answers validate eval JSONL and metric plumbing only; this is not a real model result.",
    }
    write_jsonl(reports / "eval_framework_reference.jsonl", rows)
    (reports / "framework_check.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Framework Check",
        "",
        f"- Overall: {'PASS' if result['ok'] else 'FAIL'}",
        "- Backend: `reference`",
        "- Metric source: `framework_reference`",
        "- Real model metric: no",
        f"- Rows checked: {summary['count']}",
        f"- Format pass rate: {summary['format_pass_rate'] * 100:.1f}%",
        f"- Constraint hit rate: {summary['constraint_hit_rate'] * 100:.1f}%",
        f"- Evidence coverage: {summary['evidence_coverage'] * 100:.1f}%",
        f"- Hallucination rate: {summary['hallucination_rate'] * 100:.1f}%",
        "",
        "This check intentionally writes `framework_check=true` rows and is excluded from `reports/eval_results.jsonl` by `scripts/09_collect_report.py`.",
    ]
    (reports / "framework_check.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["ok"] else 1)


if __name__ == "__main__":
    main()
