#!/usr/bin/env bash
set -euo pipefail

mkdir -p reports runs
{
  echo "# Environment Report"
  echo
  echo "- Timestamp: $(date -Iseconds)"
  echo "- Python: $(python --version 2>&1)"
  echo "- Working directory: $(pwd)"
  echo
  echo "## Disk"
  df -h . || true
  echo
  echo "## GPU"
  if command -v nvidia-smi >/dev/null 2>&1; then
    nvidia-smi 2>&1 || true
  else
    echo "nvidia-smi not found."
  fi
  echo
  echo "## Python Packages"
  python - <<'PY' || true
import importlib.util
for name in ["torch", "transformers", "datasets", "peft", "trl", "llamafactory", "vllm", "sglang", "openai"]:
    print(f"{name}: {'installed' if importlib.util.find_spec(name) else 'missing'}")
PY
  echo
  echo "## Current Run Policy"
  echo "GPU runtime is available in this environment. This project completed the reduced 1.5B path because only Qwen2.5-1.5B-Instruct was locally cached and root disk space was limited for larger downloads."
  echo "vLLM may require VLLM_PYTHON_OPTIMIZE=1, ENFORCE_EAGER=1, DISABLE_ASYNC_SCHEDULING=1, and DISABLE_CHUNKED_PREFILL=1 with the current Torch/vLLM stack."
} > reports/env.md

echo "Wrote reports/env.md"

