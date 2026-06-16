# Environment Report

- Timestamp: 2026-06-15T22:05:24+08:00
- Python: Python 3.12.3
- Working directory: /root/workspace/EcomAlign-Qwen

## Disk
Filesystem      Size  Used Avail Use% Mounted on
overlay          30G   27G  3.1G  90% /

## GPU
Mon Jun 15 22:05:24 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 580.82.09              Driver Version: 580.82.09      CUDA Version: 13.0     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA RTX PRO 6000 Blac...    On  |   00000000:98:00.0 Off |                  Off |
| N/A   30C    P8             35W /  600W |       0MiB /  97887MiB |      0%      Default |
|                                         |                        |             Disabled |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+

## Python Packages
torch: installed
transformers: installed
datasets: installed
peft: installed
trl: installed
llamafactory: installed
vllm: installed
sglang: missing
openai: installed

## Current Run Policy
GPU runtime is available in this environment. This project completed the reduced 1.5B path because only Qwen2.5-1.5B-Instruct was locally cached and root disk space was limited for larger downloads.
vLLM may require VLLM_PYTHON_OPTIMIZE=1, ENFORCE_EAGER=1, DISABLE_ASYNC_SCHEDULING=1, and DISABLE_CHUNKED_PREFILL=1 with the current Torch/vLLM stack.
