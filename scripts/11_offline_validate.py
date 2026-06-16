#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import stat
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "requirements.txt",
    "configs/dataset_info.json",
    "configs/sft_qwen25_7b_lora.yaml",
    "configs/sft_qwen25_3b_lora.yaml",
    "configs/sft_qwen25_15b_lora.yaml",
    "configs/dpo_qwen25_7b_lora.yaml",
    "configs/dpo_qwen25_3b_lora.yaml",
    "configs/dpo_qwen25_15b_lora.yaml",
    "configs/orpo_qwen25_7b_lora.yaml",
    "configs/orpo_qwen25_3b_lora.yaml",
    "configs/orpo_qwen25_15b_lora.yaml",
    "configs/infer_base.yaml",
    "configs/infer_sft.yaml",
    "data/raw/seed_tasks.json",
    "data/processed/ecom_sft_train.json",
    "data/processed/ecom_sft_eval.json",
    "data/processed/ecom_pref_train.json",
    "data/processed/ecom_pref_eval.json",
    "data/processed/eval_set.jsonl",
    "data/processed/dataset_info.json",
    "scripts/00_check_env.sh",
    "scripts/01_prepare_data.py",
    "scripts/02_register_dataset.py",
    "scripts/03_train_sft.sh",
    "scripts/04_train_dpo.sh",
    "scripts/04_train_orpo.sh",
    "scripts/05_eval_models.py",
    "scripts/06_serve_vllm.sh",
    "scripts/07_serve_sglang.sh",
    "scripts/08_benchmark_serving.py",
    "scripts/09_collect_report.py",
    "scripts/10_smoke_test_when_gpu_ready.sh",
    "scripts/11_offline_validate.py",
    "scripts/12_run_pipeline.sh",
    "scripts/13_runtime_status.py",
    "scripts/14_validate_configs.py",
    "scripts/15_framework_check.py",
    "scripts/16_make_runtime_config.py",
    "docs/gpu_runbook.md",
]

EXECUTABLE_SCRIPTS = [
    "scripts/00_check_env.sh",
    "scripts/01_prepare_data.py",
    "scripts/02_register_dataset.py",
    "scripts/03_train_sft.sh",
    "scripts/04_train_dpo.sh",
    "scripts/04_train_orpo.sh",
    "scripts/05_eval_models.py",
    "scripts/06_serve_vllm.sh",
    "scripts/07_serve_sglang.sh",
    "scripts/08_benchmark_serving.py",
    "scripts/09_collect_report.py",
    "scripts/10_smoke_test_when_gpu_ready.sh",
    "scripts/11_offline_validate.py",
    "scripts/12_run_pipeline.sh",
    "scripts/13_runtime_status.py",
    "scripts/14_validate_configs.py",
    "scripts/15_framework_check.py",
    "scripts/16_make_runtime_config.py",
]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def check_required_files() -> list[dict[str, Any]]:
    rows = []
    for rel in REQUIRED_FILES:
        path = ROOT / rel
        rows.append({"name": rel, "ok": path.exists(), "detail": "exists" if path.exists() else "missing"})
    return rows


def check_executable_bits() -> list[dict[str, Any]]:
    rows = []
    for rel in EXECUTABLE_SCRIPTS:
        path = ROOT / rel
        ok = path.exists() and bool(path.stat().st_mode & stat.S_IXUSR)
        rows.append({"name": rel, "ok": ok, "detail": "executable" if ok else "not executable or missing"})
    return rows


def check_data() -> list[dict[str, Any]]:
    checks = []
    processed = ROOT / "data" / "processed"
    expected_counts = {
        "ecom_sft_train.json": 1080,
        "ecom_sft_eval.json": 120,
        "ecom_pref_train.json": 360,
        "ecom_pref_eval.json": 40,
        "eval_set.jsonl": 200,
    }
    required_keys = {
        "ecom_sft_train.json": {"instruction", "input", "output", "task_type", "constraints", "risk_tags", "meta"},
        "ecom_sft_eval.json": {"instruction", "input", "output", "task_type", "constraints", "risk_tags", "meta"},
        "ecom_pref_train.json": {"instruction", "input", "chosen", "rejected", "task_type", "constraints", "risk_tags", "meta"},
        "ecom_pref_eval.json": {"instruction", "input", "chosen", "rejected", "task_type", "constraints", "risk_tags", "meta"},
        "eval_set.jsonl": {"id", "prompt", "reference", "task_type", "constraints", "risk_tags", "meta"},
    }
    for name, expected in expected_counts.items():
        path = processed / name
        if not path.exists():
            checks.append({"name": name, "ok": False, "detail": "missing"})
            continue
        rows = load_jsonl(path) if name.endswith(".jsonl") else load_json(path)
        count_ok = len(rows) == expected
        keys_ok = bool(rows) and required_keys[name].issubset(rows[0])
        checks.append({
            "name": name,
            "ok": count_ok and keys_ok,
            "detail": f"count={len(rows)} expected={expected} keys_ok={keys_ok}",
        })
    return checks


def check_dataset_info() -> list[dict[str, Any]]:
    path = ROOT / "data" / "processed" / "dataset_info.json"
    if not path.exists():
        return [{"name": "dataset_info", "ok": False, "detail": "missing"}]
    info = load_json(path)
    checks = []
    for key in ["ecom_sft", "ecom_pref"]:
        item = info.get(key, {})
        file_name = item.get("file_name")
        exists = bool(file_name) and (ROOT / "data" / "processed" / file_name).exists()
        checks.append({"name": f"dataset_info.{key}", "ok": exists, "detail": f"file_name={file_name}"})
    return checks


def check_reports() -> list[dict[str, Any]]:
    reports = ROOT / "reports"
    names = [
        "env.md",
        "smoke_test.md",
        "train_sft_log.md",
        "train_dpo_log.md",
        "train_orpo_log.md",
        "eval_summary.md",
        "serving_benchmark.md",
        "failure_cases.md",
        "final_report.md",
        "resume_bullets.md",
        "interview_qa.md",
    ]
    return [
        {"name": f"reports/{name}", "ok": (reports / name).exists(), "detail": "exists" if (reports / name).exists() else "missing"}
        for name in names
    ]


def write_outputs(checks: dict[str, list[dict[str, Any]]]) -> int:
    all_rows = [row for group in checks.values() for row in group]
    ok = all(row["ok"] for row in all_rows)
    summary = {
        "ok": ok,
        "total_checks": len(all_rows),
        "failed_checks": [row for row in all_rows if not row["ok"]],
        "groups": checks,
    }
    reports = ROOT / "reports"
    reports.mkdir(exist_ok=True)
    (reports / "offline_validation.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = ["# Offline Validation", "", f"- Overall: {'PASS' if ok else 'FAIL'}", f"- Total checks: {len(all_rows)}", f"- Failed checks: {len(summary['failed_checks'])}", ""]
    for group_name, rows in checks.items():
        lines.extend([f"## {group_name}", "", "| Check | Status | Detail |", "| --- | --- | --- |"])
        for row in rows:
            lines.append(f"| `{row['name']}` | {'PASS' if row['ok'] else 'FAIL'} | {row['detail']} |")
        lines.append("")
    lines.extend([
        "## Deferred Runtime Gates",
        "",
        "These are intentionally not executed while GPU is unavailable:",
        "",
        "- Qwen tokenizer/model download.",
        "- `llamafactory-cli train --help` if LLaMA-Factory is not installed.",
        "- Tiny smoke training startup.",
        "- SFT/DPO/ORPO training.",
        "- vLLM/SGLang serving and benchmark.",
    ])
    (reports / "offline_validation.md").write_text("\n".join(lines), encoding="utf-8")
    return 0 if ok else 1


def main() -> None:
    checks = {
        "required_files": check_required_files(),
        "executable_bits": check_executable_bits(),
        "data": check_data(),
        "dataset_info": check_dataset_info(),
        "reports": check_reports(),
    }
    raise SystemExit(write_outputs(checks))


if __name__ == "__main__":
    main()
