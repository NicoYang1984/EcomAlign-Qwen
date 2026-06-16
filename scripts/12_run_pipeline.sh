#!/usr/bin/env bash
set -euo pipefail

MODE="${MODE:-dry-run}"
MODEL_SIZE="${MODEL_SIZE:-7b}"
ALIGNMENT="${ALIGNMENT:-dpo}"
PHASE="${PHASE:-all}"
BASE_URL="${BASE_URL:-http://localhost:8000/v1}"

run_cmd() {
  echo "+ $*"
  if [[ "${MODE}" == "execute" ]]; then
    "$@"
  fi
}

run_shell() {
  echo "+ $*"
  if [[ "${MODE}" == "execute" ]]; then
    bash -lc "$*"
  fi
}

need_execute_note() {
  if [[ "${MODE}" != "execute" ]]; then
    echo
    echo "Dry run only. Set MODE=execute to run commands after GPU, dependencies, and model access are ready."
    echo
  fi
}

phase_env() {
  run_cmd bash scripts/00_check_env.sh
}

phase_data() {
  run_cmd python scripts/01_prepare_data.py --mode full --seed 42
  run_cmd python scripts/02_register_dataset.py
}

phase_smoke() {
  run_shell "MODEL_SIZE=${MODEL_SIZE} bash scripts/10_smoke_test_when_gpu_ready.sh"
}

phase_sft() {
  run_shell "MODEL_SIZE=${MODEL_SIZE} bash scripts/03_train_sft.sh"
}

phase_serve() {
  local model_name adapter_path lora_name
  case "${MODEL_SIZE}" in
    7b)
      model_name="Qwen/Qwen2.5-7B-Instruct"
      adapter_path="./saves/qwen25_7b_ecom_sft"
      ;;
    3b)
      model_name="Qwen/Qwen2.5-3B-Instruct"
      adapter_path="./saves/qwen25_3b_ecom_sft"
      ;;
    1.5b|15b)
      model_name="Qwen/Qwen2.5-1.5B-Instruct"
      adapter_path="./saves/qwen25_15b_ecom_sft"
      ;;
    *)
      echo "Unsupported MODEL_SIZE=${MODEL_SIZE}" >&2
      exit 2
      ;;
  esac
  lora_name="ecom_sft"
  run_shell "MODEL_NAME=${model_name} LORA_NAME=${lora_name} ADAPTER_PATH=${adapter_path} bash scripts/06_serve_vllm.sh"
}

phase_eval() {
  run_cmd python scripts/05_eval_models.py --model sft --backend openai --base-url "${BASE_URL}" --input data/processed/eval_set.jsonl --out reports/eval_sft.jsonl
}

phase_benchmark() {
  run_cmd python scripts/08_benchmark_serving.py --base-url "${BASE_URL}" --model ecom_sft --input data/processed/eval_set.jsonl --limit 100 --concurrency 8 --out reports/serving_benchmark.json
}

phase_align() {
  case "${ALIGNMENT}" in
    dpo)
      run_shell "MODEL_SIZE=${MODEL_SIZE} bash scripts/04_train_dpo.sh"
      ;;
    orpo)
      run_shell "MODEL_SIZE=${MODEL_SIZE} bash scripts/04_train_orpo.sh"
      ;;
    none)
      echo "Skipping alignment because ALIGNMENT=none"
      ;;
    *)
      echo "Unsupported ALIGNMENT=${ALIGNMENT}; use dpo, orpo, or none" >&2
      exit 2
      ;;
  esac
}

phase_report() {
  run_cmd python scripts/15_framework_check.py
  run_cmd python scripts/14_validate_configs.py
  run_cmd python scripts/13_runtime_status.py
  run_cmd python scripts/11_offline_validate.py
  run_cmd python scripts/09_collect_report.py
}

main() {
  cd "$(dirname "$0")/.."
  echo "Pipeline mode: ${MODE}"
  echo "Model size: ${MODEL_SIZE}"
  echo "Alignment: ${ALIGNMENT}"
  echo "Phase: ${PHASE}"
  need_execute_note

  case "${PHASE}" in
    all)
      phase_env
      phase_data
      phase_smoke
      phase_sft
      echo "Serving is long-running; run PHASE=serve in a separate terminal after SFT completes."
      echo "Then run PHASE=eval and PHASE=benchmark from another terminal."
      phase_align
      phase_report
      ;;
    env) phase_env ;;
    data) phase_data ;;
    smoke) phase_smoke ;;
    sft) phase_sft ;;
    serve) phase_serve ;;
    eval) phase_eval ;;
    benchmark) phase_benchmark ;;
    align) phase_align ;;
    report) phase_report ;;
    *)
      echo "Unsupported PHASE=${PHASE}" >&2
      exit 2
      ;;
  esac
}

main "$@"

