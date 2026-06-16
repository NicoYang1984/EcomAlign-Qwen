#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


def exists(rel: str) -> bool:
    return (ROOT / rel).exists()


def nonempty(rel: str) -> bool:
    path = ROOT / rel
    return path.exists() and path.stat().st_size > 0


def contains(rel: str, needle: str) -> bool:
    path = ROOT / rel
    return path.exists() and needle in path.read_text(encoding="utf-8", errors="replace")


def status(name: str, done: bool, evidence: str, note: str = "") -> dict[str, Any]:
    return {
        "name": name,
        "done": done,
        "evidence": evidence,
        "note": note,
    }


def main() -> None:
    checks = [
        status(
            "repository_skeleton",
            exists("README.md") and exists("src/ecomalign/data_builder.py") and exists("scripts/03_train_sft.sh"),
            "README.md, src/ecomalign/, scripts/",
        ),
        status(
            "full_data_prepared",
            exists("data/processed/ecom_sft_train.json") and exists("data/processed/eval_set.jsonl"),
            "data/processed/ecom_sft_train.json, data/processed/eval_set.jsonl",
        ),
        status(
            "dataset_registered",
            exists("data/processed/dataset_info.json"),
            "data/processed/dataset_info.json",
        ),
        status(
            "offline_validation_passed",
            contains("reports/offline_validation.json", '"ok": true'),
            "reports/offline_validation.json",
        ),
        status(
            "smoke_test_runtime",
            contains("reports/smoke_test.md", "Smoke test completed"),
            "reports/smoke_test.md",
            "Deferred until GPU/model/dependencies are available.",
        ),
        status(
            "sft_training_runtime",
            exists("runs/sft_train.log") and not contains("reports/train_sft_log.md", "Not executed yet"),
            "runs/sft_train.log, reports/train_sft_log.md",
            "Deferred until smoke test and GPU are available.",
        ),
        status(
            "sft_adapter_available",
            exists("saves/qwen25_7b_ecom_sft") or exists("saves/qwen25_3b_ecom_sft") or exists("saves/qwen25_15b_ecom_sft"),
            "saves/qwen25_*_ecom_sft",
            "Expected after SFT completes.",
        ),
        status(
            "alignment_runtime",
            exists("runs/dpo_train.log") or exists("runs/orpo_train.log"),
            "runs/dpo_train.log or runs/orpo_train.log",
            "Optional fallback gate; DPO/ORPO may be skipped if resources are insufficient.",
        ),
        status(
            "model_eval_runtime",
            exists("reports/eval_sft.jsonl") or exists("reports/eval_dpo.jsonl") or exists("reports/eval_orpo.jsonl"),
            "reports/eval_*.jsonl",
            "Requires vLLM/OpenAI-compatible endpoint or local Transformers generation.",
        ),
        status(
            "serving_benchmark_runtime",
            nonempty("reports/serving_benchmark.json"),
            "reports/serving_benchmark.json",
            "Requires running vLLM/SGLang endpoint.",
        ),
        status(
            "final_report_generated",
            nonempty("reports/final_report.md"),
            "reports/final_report.md",
        ),
    ]

    runtime_done = all(item["done"] for item in checks if item["name"] not in {"alignment_runtime"})
    summary = {
        "runtime_done": runtime_done,
        "done_count": sum(1 for item in checks if item["done"]),
        "total_count": len(checks),
        "checks": checks,
    }

    reports = ROOT / "reports"
    reports.mkdir(exist_ok=True)
    (reports / "runtime_status.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Runtime Status",
        "",
        f"- Runtime complete: {'yes' if runtime_done else 'no'}",
        f"- Done checks: {summary['done_count']} / {summary['total_count']}",
        "",
        "| Gate | Status | Evidence | Note |",
        "| --- | --- | --- | --- |",
    ]
    for item in checks:
        lines.append(
            f"| `{item['name']}` | {'DONE' if item['done'] else 'PENDING'} | `{item['evidence']}` | {item['note']} |"
        )
    if runtime_done:
        lines.extend(
            [
                "",
                "## Current Blockers",
                "",
                "- None. Runtime smoke, SFT/DPO, model evaluation, and serving benchmark artifacts are present.",
            ]
        )
    else:
        lines.extend(
            [
                "",
                "## Current Blockers",
                "",
                "- GPU/model runtime gates remain pending if smoke/SFT/serving/eval rows are PENDING.",
                "- Do not fill model metrics until `reports/eval_*.jsonl` and `reports/serving_benchmark.json` come from real runtime commands.",
            ]
        )
    (reports / "runtime_status.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

