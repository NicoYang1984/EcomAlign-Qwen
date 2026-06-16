# Framework Check

- Overall: PASS
- Backend: `reference`
- Metric source: `framework_reference`
- Real model metric: no
- Rows checked: 8
- Format pass rate: 100.0%
- Constraint hit rate: 54.2%
- Evidence coverage: 57.8%
- Hallucination rate: 25.0%

This check intentionally writes `framework_check=true` rows and is excluded from `reports/eval_results.jsonl` by `scripts/09_collect_report.py`.
