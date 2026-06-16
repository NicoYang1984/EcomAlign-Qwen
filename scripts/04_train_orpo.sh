#!/usr/bin/env bash
set -euo pipefail

MODEL_SIZE="${MODEL_SIZE:-7b}"
MODEL_PATH="${MODEL_PATH:-}"
ADAPTER_DIR="saves/qwen25_${MODEL_SIZE}_ecom_sft"

case "${MODEL_SIZE}" in
  7b)
    DEFAULT_CONFIG="configs/orpo_qwen25_7b_lora.yaml"
    ;;
  3b)
    DEFAULT_CONFIG="configs/orpo_qwen25_3b_lora.yaml"
    ;;
  1.5b|15b)
    MODEL_SIZE="15b"
    DEFAULT_CONFIG="configs/orpo_qwen25_15b_lora.yaml"
    ADAPTER_DIR="saves/qwen25_15b_ecom_sft"
    ;;
  *)
    echo "Unsupported MODEL_SIZE=${MODEL_SIZE}; use 7b, 3b, or 1.5b" >&2
    exit 2
    ;;
esac

CONFIG="${CONFIG:-${DEFAULT_CONFIG}}"

if [[ -n "${MODEL_PATH}" ]]; then
  RUNTIME_CONFIG="runs/runtime_${MODEL_SIZE}_orpo.yaml"
  python scripts/16_make_runtime_config.py --src "${CONFIG}" --out "${RUNTIME_CONFIG}" --model-path "${MODEL_PATH}"
  CONFIG="${RUNTIME_CONFIG}"
fi

mkdir -p reports runs saves
{
  echo "# ORPO Training Log"
  echo
  echo "- Started: $(date -Iseconds)"
  echo "- Model size: ${MODEL_SIZE}"
  echo "- Config: ${CONFIG}"
  echo
  if command -v nvidia-smi >/dev/null 2>&1; then nvidia-smi 2>&1 || true; else echo "nvidia-smi not found."; fi
} > reports/train_orpo_log.md

if [[ ! -d "${ADAPTER_DIR}" ]]; then
  echo "SFT adapter not found at ${ADAPTER_DIR}. Run SFT first or set CONFIG to an ORPO config that points at an existing adapter." | tee -a reports/train_orpo_log.md
  exit 1
fi

llamafactory-cli train "${CONFIG}" 2>&1 | tee runs/orpo_train.log

{
  echo
  echo "- Finished: $(date -Iseconds)"
  echo
  echo "## Last Log Lines"
  tail -n 80 runs/orpo_train.log
} >> reports/train_orpo_log.md
