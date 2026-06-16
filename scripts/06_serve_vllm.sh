#!/usr/bin/env bash
set -euo pipefail

MODEL_NAME="${MODEL_NAME:-Qwen/Qwen2.5-7B-Instruct}"
LORA_NAME="${LORA_NAME:-ecom_sft}"
ADAPTER_PATH="${ADAPTER_PATH:-${SFT_ADAPTER:-./saves/qwen25_7b_ecom_sft}}"
PORT="${PORT:-8000}"
GPU_MEMORY_UTILIZATION="${GPU_MEMORY_UTILIZATION:-0.9}"
MAX_MODEL_LEN="${MAX_MODEL_LEN:-4096}"
PYTHON_BIN="${PYTHON_BIN:-python}"
VLLM_PYTHON_OPTIMIZE="${VLLM_PYTHON_OPTIMIZE:-1}"
ENFORCE_EAGER="${ENFORCE_EAGER:-0}"
DISABLE_ASYNC_SCHEDULING="${DISABLE_ASYNC_SCHEDULING:-0}"
DISABLE_CHUNKED_PREFILL="${DISABLE_CHUNKED_PREFILL:-0}"
EXTRA_VLLM_ARGS="${EXTRA_VLLM_ARGS:-}"

if [[ ! -d "${ADAPTER_PATH}" ]]; then
  echo "Adapter path not found: ${ADAPTER_PATH}" >&2
  echo "Set ADAPTER_PATH=./saves/<adapter_dir> after training, or use SFT_ADAPTER for backward compatibility." >&2
  exit 1
fi

python_args=()
if [[ "${VLLM_PYTHON_OPTIMIZE}" == "1" ]]; then
  python_args+=("-O")
fi

vllm_args=(
  -m vllm.entrypoints.openai.api_server
  --model "${MODEL_NAME}"
  --trust-remote-code
  --enable-lora
  --lora-modules "${LORA_NAME}=${ADAPTER_PATH}"
  --gpu-memory-utilization "${GPU_MEMORY_UTILIZATION}"
  --max-model-len "${MAX_MODEL_LEN}"
  --port "${PORT}"
)

if [[ "${ENFORCE_EAGER}" == "1" ]]; then
  vllm_args+=(--enforce-eager)
fi
if [[ "${DISABLE_ASYNC_SCHEDULING}" == "1" ]]; then
  vllm_args+=(--no-async-scheduling)
fi
if [[ "${DISABLE_CHUNKED_PREFILL}" == "1" ]]; then
  vllm_args+=(--no-enable-chunked-prefill)
fi
if [[ -n "${EXTRA_VLLM_ARGS}" ]]; then
  # shellcheck disable=SC2206
  extra_args=(${EXTRA_VLLM_ARGS})
  vllm_args+=("${extra_args[@]}")
fi

"${PYTHON_BIN}" "${python_args[@]}" "${vllm_args[@]}"
