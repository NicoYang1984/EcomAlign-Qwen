#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"

SFT_CONFIGS = [
    "configs/sft_qwen25_7b_lora.yaml",
    "configs/sft_qwen25_3b_lora.yaml",
    "configs/sft_qwen25_15b_lora.yaml",
    "configs/sft_qwen25_7b_lora_smoke.yaml",
    "configs/sft_qwen25_3b_lora_smoke.yaml",
    "configs/sft_qwen25_15b_lora_smoke.yaml",
]
DPO_CONFIGS = [
    "configs/dpo_qwen25_7b_lora.yaml",
    "configs/dpo_qwen25_3b_lora.yaml",
    "configs/dpo_qwen25_15b_lora.yaml",
]
ORPO_CONFIGS = [
    "configs/orpo_qwen25_7b_lora.yaml",
    "configs/orpo_qwen25_3b_lora.yaml",
    "configs/orpo_qwen25_15b_lora.yaml",
]


def load_yaml(rel: str) -> dict[str, Any]:
    path = ROOT / rel
    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise ValueError(f"{rel} did not parse to a mapping")
    return data


def check(name: str, ok: bool, detail: str) -> dict[str, Any]:
    return {"name": name, "ok": bool(ok), "detail": detail}


def validate_dataset_info() -> list[dict[str, Any]]:
    rows = []
    for rel in ["configs/dataset_info.json", "data/processed/dataset_info.json"]:
        path = ROOT / rel
        if not path.exists():
            rows.append(check(rel, False, "missing"))
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        rows.append(check(f"{rel}:ecom_sft", data.get("ecom_sft", {}).get("file_name") == "ecom_sft_train.json", "SFT file_name"))
        rows.append(check(f"{rel}:ecom_pref", data.get("ecom_pref", {}).get("file_name") == "ecom_pref_train.json" and data.get("ecom_pref", {}).get("ranking") is True, "preference file_name and ranking"))
    return rows


def validate_stage_config(rel: str, expected_stage: str) -> list[dict[str, Any]]:
    rows = []
    try:
        cfg = load_yaml(rel)
    except Exception as exc:
        return [check(rel, False, f"YAML parse failed: {exc}")]
    rows.append(check(f"{rel}:stage", cfg.get("stage") == expected_stage, f"stage={cfg.get('stage')} expected={expected_stage}"))
    rows.append(check(f"{rel}:model", isinstance(cfg.get("model_name_or_path"), str) and cfg["model_name_or_path"].startswith("Qwen/"), f"model={cfg.get('model_name_or_path')}"))
    rows.append(check(f"{rel}:dataset_dir", cfg.get("dataset_dir") == "./data/processed", f"dataset_dir={cfg.get('dataset_dir')}"))
    rows.append(check(f"{rel}:template", cfg.get("template") == "qwen", f"template={cfg.get('template')}"))
    rows.append(check(f"{rel}:lora", cfg.get("finetuning_type") == "lora" and "lora_rank" in cfg, "LoRA fields present"))
    rows.append(check(f"{rel}:output_dir", isinstance(cfg.get("output_dir"), str) and cfg["output_dir"].startswith("./saves/"), f"output_dir={cfg.get('output_dir')}"))
    if expected_stage == "sft":
        rows.append(check(f"{rel}:dataset", cfg.get("dataset") == "ecom_sft", f"dataset={cfg.get('dataset')}"))
    else:
        rows.append(check(f"{rel}:dataset", cfg.get("dataset") == "ecom_pref", f"dataset={cfg.get('dataset')}"))
        rows.append(check(f"{rel}:adapter", isinstance(cfg.get("adapter_name_or_path"), str) and cfg["adapter_name_or_path"].startswith("./saves/"), f"adapter={cfg.get('adapter_name_or_path')}"))
    if rel.endswith("_smoke.yaml"):
        rows.append(check(f"{rel}:smoke_limits", cfg.get("max_samples") == 32 and cfg.get("max_steps") == 2, f"max_samples={cfg.get('max_samples')} max_steps={cfg.get('max_steps')}"))
    return rows


def write_reports(rows: list[dict[str, Any]]) -> int:
    REPORTS.mkdir(exist_ok=True)
    ok = all(row["ok"] for row in rows)
    summary = {
        "ok": ok,
        "total_checks": len(rows),
        "failed_checks": [row for row in rows if not row["ok"]],
        "checks": rows,
    }
    (REPORTS / "config_validation.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    lines = [
        "# Config Validation",
        "",
        f"- Overall: {'PASS' if ok else 'FAIL'}",
        f"- Total checks: {len(rows)}",
        f"- Failed checks: {len(summary['failed_checks'])}",
        "",
        "| Check | Status | Detail |",
        "| --- | --- | --- |",
    ]
    for row in rows:
        lines.append(f"| `{row['name']}` | {'PASS' if row['ok'] else 'FAIL'} | {row['detail']} |")
    (REPORTS / "config_validation.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if ok else 1


def main() -> None:
    rows: list[dict[str, Any]] = []
    rows.extend(validate_dataset_info())
    for rel in SFT_CONFIGS:
        rows.extend(validate_stage_config(rel, "sft"))
    for rel in DPO_CONFIGS:
        rows.extend(validate_stage_config(rel, "dpo"))
    for rel in ORPO_CONFIGS:
        rows.extend(validate_stage_config(rel, "orpo"))
    raise SystemExit(write_reports(rows))


if __name__ == "__main__":
    main()
