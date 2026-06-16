#!/usr/bin/env bash
set -euo pipefail

MODEL_NAME="${MODEL_NAME:-Qwen/Qwen2.5-7B-Instruct}"
PORT="${PORT:-30000}"

python -m sglang.launch_server \
  --model-path "${MODEL_NAME}" \
  --host 0.0.0.0 \
  --port "${PORT}" \
  --trust-remote-code

