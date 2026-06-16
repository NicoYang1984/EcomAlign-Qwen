# Offline Validation

- Overall: PASS
- Total checks: 76
- Failed checks: 0

## required_files

| Check | Status | Detail |
| --- | --- | --- |
| `README.md` | PASS | exists |
| `requirements.txt` | PASS | exists |
| `configs/dataset_info.json` | PASS | exists |
| `configs/sft_qwen25_7b_lora.yaml` | PASS | exists |
| `configs/sft_qwen25_3b_lora.yaml` | PASS | exists |
| `configs/sft_qwen25_15b_lora.yaml` | PASS | exists |
| `configs/dpo_qwen25_7b_lora.yaml` | PASS | exists |
| `configs/dpo_qwen25_3b_lora.yaml` | PASS | exists |
| `configs/dpo_qwen25_15b_lora.yaml` | PASS | exists |
| `configs/orpo_qwen25_7b_lora.yaml` | PASS | exists |
| `configs/orpo_qwen25_3b_lora.yaml` | PASS | exists |
| `configs/orpo_qwen25_15b_lora.yaml` | PASS | exists |
| `configs/infer_base.yaml` | PASS | exists |
| `configs/infer_sft.yaml` | PASS | exists |
| `data/raw/seed_tasks.json` | PASS | exists |
| `data/processed/ecom_sft_train.json` | PASS | exists |
| `data/processed/ecom_sft_eval.json` | PASS | exists |
| `data/processed/ecom_pref_train.json` | PASS | exists |
| `data/processed/ecom_pref_eval.json` | PASS | exists |
| `data/processed/eval_set.jsonl` | PASS | exists |
| `data/processed/dataset_info.json` | PASS | exists |
| `scripts/00_check_env.sh` | PASS | exists |
| `scripts/01_prepare_data.py` | PASS | exists |
| `scripts/02_register_dataset.py` | PASS | exists |
| `scripts/03_train_sft.sh` | PASS | exists |
| `scripts/04_train_dpo.sh` | PASS | exists |
| `scripts/04_train_orpo.sh` | PASS | exists |
| `scripts/05_eval_models.py` | PASS | exists |
| `scripts/06_serve_vllm.sh` | PASS | exists |
| `scripts/07_serve_sglang.sh` | PASS | exists |
| `scripts/08_benchmark_serving.py` | PASS | exists |
| `scripts/09_collect_report.py` | PASS | exists |
| `scripts/10_smoke_test_when_gpu_ready.sh` | PASS | exists |
| `scripts/11_offline_validate.py` | PASS | exists |
| `scripts/12_run_pipeline.sh` | PASS | exists |
| `scripts/13_runtime_status.py` | PASS | exists |
| `scripts/14_validate_configs.py` | PASS | exists |
| `scripts/15_framework_check.py` | PASS | exists |
| `scripts/16_make_runtime_config.py` | PASS | exists |
| `docs/gpu_runbook.md` | PASS | exists |

## executable_bits

| Check | Status | Detail |
| --- | --- | --- |
| `scripts/00_check_env.sh` | PASS | executable |
| `scripts/01_prepare_data.py` | PASS | executable |
| `scripts/02_register_dataset.py` | PASS | executable |
| `scripts/03_train_sft.sh` | PASS | executable |
| `scripts/04_train_dpo.sh` | PASS | executable |
| `scripts/04_train_orpo.sh` | PASS | executable |
| `scripts/05_eval_models.py` | PASS | executable |
| `scripts/06_serve_vllm.sh` | PASS | executable |
| `scripts/07_serve_sglang.sh` | PASS | executable |
| `scripts/08_benchmark_serving.py` | PASS | executable |
| `scripts/09_collect_report.py` | PASS | executable |
| `scripts/10_smoke_test_when_gpu_ready.sh` | PASS | executable |
| `scripts/11_offline_validate.py` | PASS | executable |
| `scripts/12_run_pipeline.sh` | PASS | executable |
| `scripts/13_runtime_status.py` | PASS | executable |
| `scripts/14_validate_configs.py` | PASS | executable |
| `scripts/15_framework_check.py` | PASS | executable |
| `scripts/16_make_runtime_config.py` | PASS | executable |

## data

| Check | Status | Detail |
| --- | --- | --- |
| `ecom_sft_train.json` | PASS | count=1080 expected=1080 keys_ok=True |
| `ecom_sft_eval.json` | PASS | count=120 expected=120 keys_ok=True |
| `ecom_pref_train.json` | PASS | count=360 expected=360 keys_ok=True |
| `ecom_pref_eval.json` | PASS | count=40 expected=40 keys_ok=True |
| `eval_set.jsonl` | PASS | count=200 expected=200 keys_ok=True |

## dataset_info

| Check | Status | Detail |
| --- | --- | --- |
| `dataset_info.ecom_sft` | PASS | file_name=ecom_sft_train.json |
| `dataset_info.ecom_pref` | PASS | file_name=ecom_pref_train.json |

## reports

| Check | Status | Detail |
| --- | --- | --- |
| `reports/env.md` | PASS | exists |
| `reports/smoke_test.md` | PASS | exists |
| `reports/train_sft_log.md` | PASS | exists |
| `reports/train_dpo_log.md` | PASS | exists |
| `reports/train_orpo_log.md` | PASS | exists |
| `reports/eval_summary.md` | PASS | exists |
| `reports/serving_benchmark.md` | PASS | exists |
| `reports/failure_cases.md` | PASS | exists |
| `reports/final_report.md` | PASS | exists |
| `reports/resume_bullets.md` | PASS | exists |
| `reports/interview_qa.md` | PASS | exists |

## Deferred Runtime Gates

These are intentionally not executed while GPU is unavailable:

- Qwen tokenizer/model download.
- `llamafactory-cli train --help` if LLaMA-Factory is not installed.
- Tiny smoke training startup.
- SFT/DPO/ORPO training.
- vLLM/SGLang serving and benchmark.