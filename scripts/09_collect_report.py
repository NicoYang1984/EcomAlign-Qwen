#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ecomalign.report import load_jsonl, read_text


def write_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def artifact_status(path: Path, required: bool = True, note: str = "") -> dict[str, Any]:
    return {
        "path": str(path.relative_to(ROOT)),
        "exists": path.exists(),
        "bytes": path.stat().st_size if path.exists() else 0,
        "required": required,
        "note": note,
    }


def main() -> None:
    reports = ROOT / "reports"
    reports.mkdir(exist_ok=True)
    data_summary_path = ROOT / "data" / "processed" / "data_summary.json"
    data_summary = []
    if data_summary_path.exists():
        data_summary = json.loads(data_summary_path.read_text(encoding="utf-8"))
    eval_rows = []
    eval_source_paths = [
        path
        for path in sorted(reports.glob("eval_*.jsonl"))
        if path.name != "eval_results.jsonl" and not path.name.startswith("eval_framework_")
    ]
    for path in eval_source_paths:
        eval_rows.extend(row for row in load_jsonl(path) if not row.get("framework_check"))
    if eval_rows:
        write_jsonl(reports / "eval_results.jsonl", eval_rows)
    failure_rows = [row for row in eval_rows if (not row.get("format_pass")) or row.get("hallucination_flag")][:5]

    failure_md = ["# Failure Cases", ""]
    if failure_rows:
        for row in failure_rows:
            failure_md.extend(
                [
                    f"## {row.get('id')}",
                    "",
                    f"- Task type: {row.get('task_type')}",
                    f"- Format pass: {row.get('format_pass')}",
                    f"- Hallucination flag: {row.get('hallucination_flag')}",
                    "",
                    "```text",
                    (row.get("prediction") or "")[:1200],
                    "```",
                    "",
                ]
            )
    else:
        failure_md.append("No real model evaluation failure cases are available yet.")
    (reports / "failure_cases.md").write_text("\n".join(failure_md), encoding="utf-8")

    manifest_items = [
        artifact_status(reports / "env.md", note="Environment and dependency status."),
        artifact_status(reports / "smoke_test.md", note="Runtime smoke test log; currently deferred if GPU is unavailable."),
        artifact_status(reports / "train_sft_log.md", note="SFT training log or not-run reason."),
        artifact_status(reports / "train_dpo_log.md", required=False, note="DPO training log or fallback reason."),
        artifact_status(reports / "train_orpo_log.md", required=False, note="ORPO fallback training log or not-run reason."),
        artifact_status(reports / "eval_results.jsonl", required=False, note="Aggregated real eval outputs; created after eval_*.jsonl exists."),
        artifact_status(reports / "framework_check.md", note="Reference-backed eval/metric plumbing check; not a real model metric."),
        artifact_status(reports / "framework_check.json", note="Machine-readable framework check."),
        artifact_status(reports / "eval_summary.md", note="Evaluation summary; real metrics only after runtime eval."),
        artifact_status(reports / "serving_benchmark.json", required=False, note="Serving benchmark JSON from real endpoint."),
        artifact_status(reports / "serving_benchmark.md", note="Serving benchmark markdown summary or not-run reason."),
        artifact_status(reports / "failure_cases.md", note="Failure cases from real eval if available."),
        artifact_status(reports / "runtime_status.md", note="Runtime gate audit."),
        artifact_status(reports / "config_validation.md", note="YAML/JSON training config validation."),
        artifact_status(reports / "config_validation.json", note="Machine-readable config validation."),
        artifact_status(reports / "offline_validation.md", note="No-GPU framework validation."),
        artifact_status(reports / "final_report.md", note="Collected project report."),
        artifact_status(reports / "resume_bullets.md", note="Resume bullets with no fabricated metrics."),
        artifact_status(reports / "interview_qa.md", note="Interview preparation notes."),
    ]
    write_json(reports / "artifact_manifest.json", manifest_items)
    manifest_md = ["# Artifact Manifest", "", "| Artifact | Exists | Bytes | Required | Note |", "| --- | --- | ---: | --- | --- |"]
    for item in manifest_items:
        manifest_md.append(f"| `{item['path']}` | {item['exists']} | {item['bytes']} | {item['required']} | {item['note']} |")
    (reports / "artifact_manifest.md").write_text("\n".join(manifest_md) + "\n", encoding="utf-8")

    final = [
        "# EcomAlign-Qwen Final Report",
        "",
        "## 1. 项目背景",
        "",
        "本项目构建一个面向电商复杂指令的小规模后训练闭环，覆盖数据构造、LoRA SFT、偏好对齐配置、评测、vLLM/SGLang serving 与报告生成。",
        "",
        "## 2. 技术选择",
        "",
        "- Qwen2.5-Instruct: 中文、电商和结构化输出场景的强基线。",
        "- LLaMA-Factory: 统一管理 SFT、DPO/ORPO 和 LoRA 配置。",
        "- vLLM/SGLang: 覆盖 OpenAI-compatible serving、LoRA adapter serving 和结构化推理框架对比。",
        "",
        "## 3. 数据 Schema",
        "",
        "SFT 使用 alpaca 字段 `instruction/input/output`，偏好数据使用 `instruction/input/chosen/rejected`，并保留 `task_type`、`constraints`、`risk_tags` 和 `meta` 用于评测归因。",
        "",
        "```json",
        json.dumps(data_summary, ensure_ascii=False, indent=2),
        "```",
        "",
        "## 4. 训练配置",
        "",
        "- SFT 7B config: `configs/sft_qwen25_7b_lora.yaml`",
        "- SFT fallback configs: `configs/sft_qwen25_3b_lora.yaml`, `configs/sft_qwen25_15b_lora.yaml`",
        "- DPO configs: `configs/dpo_qwen25_7b_lora.yaml`, `configs/dpo_qwen25_3b_lora.yaml`, `configs/dpo_qwen25_15b_lora.yaml`",
        "- ORPO fallback configs: `configs/orpo_qwen25_7b_lora.yaml`, `configs/orpo_qwen25_3b_lora.yaml`, `configs/orpo_qwen25_15b_lora.yaml`",
        "",
        "## 5. 真实训练日志摘要",
        "",
        read_text(reports / "train_sft_log.md", "SFT has not been run yet."),
        "",
        read_text(reports / "train_dpo_log.md", "DPO has not been run yet."),
        "",
        read_text(reports / "train_orpo_log.md", "ORPO has not been run yet."),
        "",
        "## 6. 产物清单",
        "",
        read_text(reports / "artifact_manifest.md", "Artifact manifest has not been generated yet."),
        "",
        "## 7. Framework 自检",
        "",
        read_text(reports / "framework_check.md", "Framework check has not been run yet."),
        "",
        "## 8. 配置验证",
        "",
        read_text(reports / "config_validation.md", "Config validation has not been run yet."),
        "",
        "## 9. 离线验证",
        "",
        read_text(reports / "offline_validation.md", "Offline validation has not been run yet."),
        "",
        "## 10. Runtime 状态",
        "",
        read_text(reports / "runtime_status.md", "Runtime status audit has not been run yet."),
        "",
        "## 11. 评测指标",
        "",
        read_text(reports / "eval_summary.md", "Evaluation has not been run against a real model yet."),
        "",
        "## 12. 推理压测",
        "",
        read_text(reports / "serving_benchmark.md", "Serving benchmark has not been run yet."),
        "",
        "## 13. 样例对比",
        "",
        "Base/SFT/DPO real comparison samples will be filled after model serving and evaluation complete.",
        "",
        "## 14. Failure Cases",
        "",
        read_text(reports / "failure_cases.md"),
        "",
        "## 15. 下一步改进",
        "",
        "- 长上下文商品详情与评论聚合。",
        "- RLVR 或规则奖励约束满足训练。",
        "- VLM 商品图文理解。",
        "- vLLM guided decoding / SGLang 结构化生成。",
    ]
    (reports / "final_report.md").write_text("\n".join(final), encoding="utf-8")

    resume = [
        "# Resume Bullets",
        "",
        "- 设计并搭建 Qwen2.5 面向电商复杂指令的后训练实验框架，覆盖 LoRA SFT、DPO 偏好对齐、vLLM/SGLang 推理部署的数据 schema、训练配置与评测框架。",
        "- 构造商品属性抽取、购买决策、多轮客服、跨语言长上下文四类任务模板，并为约束满足、证据覆盖和幻觉检测保留可归因元数据。",
        "",
        "注意：具体训练轮次、评测提升、吞吐和延迟数字必须在真实 full run 后再填写。",
    ]
    (reports / "resume_bullets.md").write_text("\n".join(resume), encoding="utf-8")

    qa = [
        "# Interview QA",
        "",
        "## 为什么用 LoRA？",
        "",
        "LoRA 在单卡资源下能显著降低显存和训练成本，同时保留 adapter serving 的部署灵活性。",
        "",
        "## rejected 样本怎么构造？",
        "",
        "当前框架用规则生成违反预算、禁忌条件或缺少证据的 rejected 答案。真实实验应抽样人工审查，避免模型只学习表面格式。",
        "",
        "## 如何判断幻觉减少？",
        "",
        "评测脚本检查回答中的价格、保修、材质、电池等具体参数是否能在输入证据中找到；该规则指标应结合人工 failure case 审查。",
    ]
    (reports / "interview_qa.md").write_text("\n".join(qa), encoding="utf-8")
    print("Wrote reports/final_report.md, reports/resume_bullets.md, reports/interview_qa.md")


if __name__ == "__main__":
    main()

