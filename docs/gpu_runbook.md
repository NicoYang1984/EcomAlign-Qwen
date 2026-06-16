# GPU Runbook

This runbook starts from the current framework state. Do not fill training, evaluation, or benchmark numbers manually; use only files under `reports/` and `runs/`.

## Current Completed Runtime

This workspace has completed the reduced runtime path on Qwen2.5-1.5B-Instruct because the 7B/3B models were not locally cached and root disk space was limited. Completed artifacts include:

- 1.5B smoke test: `reports/smoke_test.md`
- 1.5B SFT adapter: `saves/qwen25_15b_ecom_sft`
- 1.5B DPO adapter: `saves/qwen25_15b_ecom_dpo`
- Transformers eval: `reports/eval_sft.jsonl`, `reports/eval_dpo.jsonl`
- vLLM OpenAI-compatible eval: `reports/eval_sft_vllm.jsonl`
- vLLM benchmark: `reports/serving_benchmark.json`

The local base model used for runtime was:

```bash
/root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
```

With the current Torch/vLLM stack, plain vLLM startup can fail with `pydantic_core.ValidationError: Assertion failed, duplicate template name` from Torch Inductor. Use `VLLM_PYTHON_OPTIMIZE=1` and the eager/disable flags shown below to reproduce the successful serving path.

```bash
OMP_NUM_THREADS=1 \
MODEL_NAME=/root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306 \
LORA_NAME=ecom_sft \
ADAPTER_PATH=./saves/qwen25_15b_ecom_sft \
PORT=8000 \
GPU_MEMORY_UTILIZATION=0.4 \
MAX_MODEL_LEN=2048 \
VLLM_PYTHON_OPTIMIZE=1 \
ENFORCE_EAGER=1 \
DISABLE_ASYNC_SCHEDULING=1 \
DISABLE_CHUNKED_PREFILL=1 \
bash scripts/06_serve_vllm.sh
```

ORPO was attempted but LLaMA-Factory 0.9.5 reported `Unknown task: orpo`. SGLang is not installed in the current environment.

## 0. Original Offline State

Completed without GPU:

- Repository skeleton and local git initialization.
- Full synthetic data generation: 1080 SFT train, 120 SFT eval, 360 preference train, 40 preference eval, 200 eval examples.
- LLaMA-Factory dataset registration copied to `data/processed/dataset_info.json`.
- Training, serving, evaluation, benchmark, and report scripts.
- Static Python and shell syntax checks.

Deferred during the original no-GPU scaffold phase:

- Qwen tokenizer/model download.
- LLaMA-Factory `train --help` verification if the package is missing.
- Smoke training startup.
- SFT, DPO/ORPO, vLLM/SGLang serving, model evaluation, and serving benchmark.

## 1. Environment

```bash
cd /root/workspace/EcomAlign-Qwen
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip wheel setuptools
pip install -r requirements.txt
bash scripts/00_check_env.sh
```

If `llamafactory` or `sglang` fails to install, record the error in `reports/env.md` and continue with data/report scripts until dependencies are fixed.

The whole runtime sequence is also available as a dry-run orchestrator:

```bash
MODE=dry-run MODEL_SIZE=7b ALIGNMENT=dpo PHASE=all bash scripts/12_run_pipeline.sh
```

Use `MODE=execute` only after GPU, dependencies, and model access are ready. Serving is long-running, so execute `PHASE=serve` in a separate terminal after SFT completes.

## 2. Smoke Test

Start with 7B if GPU memory permits:

```bash
MODEL_SIZE=7b bash scripts/10_smoke_test_when_gpu_ready.sh
```

Fallback order:

```bash
MODEL_SIZE=3b bash scripts/10_smoke_test_when_gpu_ready.sh
MODEL_SIZE=1.5b bash scripts/10_smoke_test_when_gpu_ready.sh
```

The smoke script runs data generation in smoke mode, dataset registration, tokenizer load, `llamafactory-cli train --help`, a tiny SFT startup, and a reference-backend eval plumbing check. The reference check is not a model metric.

After smoke succeeds, restore full data:

```bash
python scripts/01_prepare_data.py --mode full --seed 42
python scripts/02_register_dataset.py
python scripts/09_collect_report.py
```

## 3. SFT

```bash
MODEL_SIZE=7b bash scripts/03_train_sft.sh
```

Fallback if 7B is blocked:

```bash
MODEL_SIZE=3b bash scripts/03_train_sft.sh
MODEL_SIZE=1.5b bash scripts/03_train_sft.sh
```

The script writes `runs/sft_train.log` and `reports/train_sft_log.md`.

## 4. vLLM Serving and Evaluation

For 7B SFT:

```bash
MODEL_NAME=Qwen/Qwen2.5-7B-Instruct LORA_NAME=ecom_sft ADAPTER_PATH=./saves/qwen25_7b_ecom_sft PORT=8000 bash scripts/06_serve_vllm.sh
```

For a DPO or ORPO adapter, change `LORA_NAME` and `ADAPTER_PATH`:

```bash
MODEL_NAME=Qwen/Qwen2.5-7B-Instruct LORA_NAME=ecom_dpo ADAPTER_PATH=./saves/qwen25_7b_ecom_dpo PORT=8000 bash scripts/06_serve_vllm.sh
MODEL_NAME=Qwen/Qwen2.5-7B-Instruct LORA_NAME=ecom_orpo ADAPTER_PATH=./saves/qwen25_7b_ecom_orpo PORT=8000 bash scripts/06_serve_vllm.sh
```

In another terminal:

```bash
python scripts/05_eval_models.py --model sft --backend openai --base-url http://localhost:8000/v1 --input data/processed/eval_set.jsonl --out reports/eval_sft.jsonl
python scripts/08_benchmark_serving.py --base-url http://localhost:8000/v1 --model ecom_sft --input data/processed/eval_set.jsonl --limit 100 --concurrency 8 --out reports/serving_benchmark.json
```

## 5. DPO or ORPO

Run only after a matching SFT adapter exists:

```bash
MODEL_SIZE=7b bash scripts/04_train_dpo.sh
```

Fallback:

```bash
MODEL_SIZE=3b bash scripts/04_train_dpo.sh
MODEL_SIZE=1.5b bash scripts/04_train_dpo.sh
```

If DPO is blocked by memory or dependency issues, try ORPO with the same model size:

```bash
MODEL_SIZE=7b bash scripts/04_train_orpo.sh
MODEL_SIZE=3b bash scripts/04_train_orpo.sh
MODEL_SIZE=1.5b bash scripts/04_train_orpo.sh
```

If both DPO and ORPO are blocked, keep the SFT + vLLM serving result as the completed reduced loop and record the reason in `reports/train_dpo_log.md` or `reports/train_orpo_log.md`.

## 6. Final Report

```bash
python scripts/15_framework_check.py
python scripts/14_validate_configs.py
python scripts/13_runtime_status.py
python scripts/11_offline_validate.py
python scripts/09_collect_report.py
```

Required final artifacts:

- `reports/final_report.md`
- `reports/resume_bullets.md`
- `reports/interview_qa.md`
- `reports/eval_summary.md`
- `reports/serving_benchmark.md`
- `reports/failure_cases.md`
