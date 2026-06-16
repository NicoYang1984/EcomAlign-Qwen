#!/usr/bin/env bash
set -euo pipefail

MODEL_SIZE="${MODEL_SIZE:-7b}"
MODEL_PATH="${MODEL_PATH:-}"
CONFIG="configs/sft_qwen25_${MODEL_SIZE}_lora_smoke.yaml"
MODEL_NAME="Qwen/Qwen2.5-7B-Instruct"

if [[ "${MODEL_SIZE}" == "3b" ]]; then
  MODEL_NAME="Qwen/Qwen2.5-3B-Instruct"
elif [[ "${MODEL_SIZE}" == "1.5b" || "${MODEL_SIZE}" == "15b" ]]; then
  CONFIG="configs/sft_qwen25_15b_lora_smoke.yaml"
  MODEL_NAME="Qwen/Qwen2.5-1.5B-Instruct"
fi

if [[ -n "${MODEL_PATH}" ]]; then
  MODEL_NAME="${MODEL_PATH}"
  RUNTIME_CONFIG="runs/runtime_${MODEL_SIZE}_sft_smoke.yaml"
  python scripts/16_make_runtime_config.py --src "${CONFIG}" --out "${RUNTIME_CONFIG}" --model-path "${MODEL_PATH}"
  CONFIG="${RUNTIME_CONFIG}"
fi

mkdir -p reports runs saves
{
  echo "# Smoke Test"
  echo
  echo "- Started: $(date -Iseconds)"
  echo "- Model size: ${MODEL_SIZE}"
  echo "- Model name: ${MODEL_NAME}"
  echo "- Config: ${CONFIG}"
  echo
} > reports/smoke_test.md

run_step() {
  local name="$1"
  shift
  {
    echo
    echo "## ${name}"
    echo
    echo '```text'
    "$@"
    echo '```'
  } 2>&1 | tee -a reports/smoke_test.md
}

run_step "Environment" bash scripts/00_check_env.sh
run_step "Prepare Smoke Data" python scripts/01_prepare_data.py --mode smoke --seed 42
run_step "Register Dataset" python scripts/02_register_dataset.py
run_step "Tokenizer Load" python -c "from transformers import AutoTokenizer; tok=AutoTokenizer.from_pretrained('${MODEL_NAME}', trust_remote_code=True); print(tok('hello')['input_ids'][:5])"
run_step "LLaMA-Factory Help" bash -c "llamafactory-cli train --help | head -n 40"
run_step "Tiny SFT Startup" llamafactory-cli train "${CONFIG}"
run_step "Reference Eval Script Check" python scripts/05_eval_models.py --model base --backend reference --input data/processed/eval_set.jsonl --out reports/eval_framework_reference.jsonl --limit 5 --no-summary

{
  echo
  echo "- Finished: $(date -Iseconds)"
  echo
  echo "Smoke test completed. The reference eval step validates JSONL generation and metric plumbing only; it is not a real model result."
} >> reports/smoke_test.md

