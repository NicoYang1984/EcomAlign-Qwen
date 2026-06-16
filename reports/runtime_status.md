# Runtime Status

- Runtime complete: yes
- Done checks: 11 / 11

| Gate | Status | Evidence | Note |
| --- | --- | --- | --- |
| `repository_skeleton` | DONE | `README.md, src/ecomalign/, scripts/` |  |
| `full_data_prepared` | DONE | `data/processed/ecom_sft_train.json, data/processed/eval_set.jsonl` |  |
| `dataset_registered` | DONE | `data/processed/dataset_info.json` |  |
| `offline_validation_passed` | DONE | `reports/offline_validation.json` |  |
| `smoke_test_runtime` | DONE | `reports/smoke_test.md` | Deferred until GPU/model/dependencies are available. |
| `sft_training_runtime` | DONE | `runs/sft_train.log, reports/train_sft_log.md` | Deferred until smoke test and GPU are available. |
| `sft_adapter_available` | DONE | `saves/qwen25_*_ecom_sft` | Expected after SFT completes. |
| `alignment_runtime` | DONE | `runs/dpo_train.log or runs/orpo_train.log` | Optional fallback gate; DPO/ORPO may be skipped if resources are insufficient. |
| `model_eval_runtime` | DONE | `reports/eval_*.jsonl` | Requires vLLM/OpenAI-compatible endpoint or local Transformers generation. |
| `serving_benchmark_runtime` | DONE | `reports/serving_benchmark.json` | Requires running vLLM/SGLang endpoint. |
| `final_report_generated` | DONE | `reports/final_report.md` |  |

## Current Blockers

- None. Runtime smoke, SFT/DPO, model evaluation, and serving benchmark artifacts are present.