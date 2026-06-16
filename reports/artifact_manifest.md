# Artifact Manifest

| Artifact | Exists | Bytes | Required | Note |
| --- | --- | ---: | --- | --- |
| `reports/env.md` | True | 2491 | True | Environment and dependency status. |
| `reports/smoke_test.md` | True | 25432 | True | Runtime smoke test log; currently deferred if GPU is unavailable. |
| `reports/train_sft_log.md` | True | 5623 | True | SFT training log or not-run reason. |
| `reports/train_dpo_log.md` | True | 7588 | False | DPO training log or fallback reason. |
| `reports/train_orpo_log.md` | True | 1803 | False | ORPO fallback training log or not-run reason. |
| `reports/eval_results.jsonl` | True | 120003 | False | Aggregated real eval outputs; created after eval_*.jsonl exists. |
| `reports/framework_check.md` | True | 396 | True | Reference-backed eval/metric plumbing check; not a real model metric. |
| `reports/framework_check.json` | True | 529 | True | Machine-readable framework check. |
| `reports/eval_summary.md` | True | 616 | True | Evaluation summary; real metrics only after runtime eval. |
| `reports/serving_benchmark.json` | True | 420 | False | Serving benchmark JSON from real endpoint. |
| `reports/serving_benchmark.md` | True | 261 | True | Serving benchmark markdown summary or not-run reason. |
| `reports/failure_cases.md` | True | 2484 | True | Failure cases from real eval if available. |
| `reports/runtime_status.md` | True | 1391 | True | Runtime gate audit. |
| `reports/config_validation.md` | True | 8177 | True | YAML/JSON training config validation. |
| `reports/config_validation.json` | True | 13080 | True | Machine-readable config validation. |
| `reports/offline_validation.md` | True | 4699 | True | No-GPU framework validation. |
| `reports/final_report.md` | True | 36826 | True | Collected project report. |
| `reports/resume_bullets.md` | True | 490 | True | Resume bullets with no fabricated metrics. |
| `reports/interview_qa.md` | True | 554 | True | Interview preparation notes. |
