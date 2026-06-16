# EcomAlign-Qwen

EcomAlign-Qwen is a compact post-training project for e-commerce instruction following with Qwen2.5. It covers synthetic data construction, LoRA SFT, preference alignment with DPO, rule-based evaluation, vLLM serving, benchmarking, and report generation.

This repository is meant to be reproducible code and evidence, not a model-weight dump. Large runtime artifacts such as LoRA adapters, checkpoints, and raw command logs are ignored by git and should be stored on local disk or a model registry.

## Current Status

The reduced runtime path has been completed with `Qwen2.5-1.5B-Instruct` because 7B/3B models were not fully available locally during the run and root disk space was tight. The project now includes:

- Data generation and LLaMA-Factory dataset registration.
- GPU smoke test evidence.
- 1.5B LoRA SFT training evidence.
- 1.5B DPO training evidence.
- Transformers backend evaluation for SFT and DPO.
- vLLM OpenAI-compatible serving for the SFT adapter.
- Serving benchmark and final report.

Key reports:

- `reports/final_report.md`
- `reports/runtime_status.md`
- `reports/eval_summary.md`
- `reports/serving_benchmark.md`
- `docs/gpu_runbook.md`

## Repository Layout

```text
configs/        LLaMA-Factory SFT/DPO/ORPO configs for 7B, 3B, and 1.5B paths
data/processed/ Synthetic SFT, preference, and eval data
scripts/        Data, training, serving, benchmark, validation, and report scripts
src/ecomalign/  Data builder, metrics, model clients, and report helpers
reports/        Runtime evidence and generated project reports
docs/           GPU runbook and operational notes
```

Ignored local-only paths:

```text
runs/           Raw command logs
saves/          LoRA adapters and checkpoints
.venv/          Local virtualenv
__pycache__/    Python bytecode
```

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip wheel setuptools
pip install -r requirements.txt

python scripts/01_prepare_data.py --mode smoke
python scripts/02_register_dataset.py
python scripts/11_offline_validate.py
python scripts/09_collect_report.py
```

For full synthetic data:

```bash
python scripts/01_prepare_data.py --mode full --seed 42
python scripts/02_register_dataset.py
```

## GPU Runtime

Use the runbook for exact commands and known compatibility notes:

```bash
sed -n '1,180p' docs/gpu_runbook.md
```

Typical SFT/DPO flow:

```bash
MODEL_SIZE=1.5b bash scripts/10_smoke_test_when_gpu_ready.sh
MODEL_SIZE=1.5b bash scripts/03_train_sft.sh
MODEL_SIZE=1.5b bash scripts/04_train_dpo.sh
```

If you have 3B/7B model files cached on a data disk, pass the exact local snapshot path:

```bash
MODEL_SIZE=3b MODEL_PATH=/path/to/Qwen2.5-3B-Instruct/snapshot bash scripts/03_train_sft.sh
```

To avoid filling a small root disk, put Hugging Face caches on a data disk:

```bash
export HF_HOME=/root/autodl-tmp/models/hf_home
export HF_HUB_CACHE=/root/autodl-tmp/models/hf_hub
export TRANSFORMERS_CACHE=/root/autodl-tmp/models/hf_hub
```

## vLLM Serving

With the current tested Torch/vLLM stack, plain vLLM startup may hit a Torch Inductor `duplicate template name` assertion. The serving script supports a runtime workaround via `python -O` and eager flags:

```bash
OMP_NUM_THREADS=1 MODEL_NAME=/path/to/Qwen2.5-1.5B-Instruct/snapshot LORA_NAME=ecom_sft ADAPTER_PATH=./saves/qwen25_15b_ecom_sft PORT=8000 GPU_MEMORY_UTILIZATION=0.4 MAX_MODEL_LEN=2048 VLLM_PYTHON_OPTIMIZE=1 ENFORCE_EAGER=1 DISABLE_ASYNC_SCHEDULING=1 DISABLE_CHUNKED_PREFILL=1 bash scripts/06_serve_vllm.sh
```

Then evaluate or benchmark through the OpenAI-compatible endpoint:

```bash
python scripts/05_eval_models.py --model sft --backend openai --model-name ecom_sft --base-url http://127.0.0.1:8000/v1 --input data/processed/eval_set.jsonl --out reports/eval_sft_vllm.jsonl --limit 40 --max-tokens 256
python scripts/08_benchmark_serving.py --base-url http://127.0.0.1:8000/v1 --model ecom_sft --input data/processed/eval_set.jsonl --limit 40 --concurrency 4 --out reports/serving_benchmark.json
```

## Validation

```bash
bash -n scripts/00_check_env.sh scripts/03_train_sft.sh scripts/04_train_dpo.sh scripts/06_serve_vllm.sh scripts/10_smoke_test_when_gpu_ready.sh
python -m compileall -q scripts src
python scripts/11_offline_validate.py
python scripts/14_validate_configs.py
python scripts/13_runtime_status.py
python scripts/09_collect_report.py
```

## Notes

- ORPO configs are included, but LLaMA-Factory 0.9.5 reported `Unknown task: orpo` in this environment.
- SGLang is optional and was not installed in the tested environment.
- The generated synthetic data is suitable for project demonstration and pipeline testing. For a production-quality alignment run, replace or audit it with human-reviewed data.
