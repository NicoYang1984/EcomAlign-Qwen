# EcomAlign-Qwen Final Report

## 1. 项目背景

本项目构建一个面向电商复杂指令的小规模后训练闭环，覆盖数据构造、LoRA SFT、偏好对齐配置、评测、vLLM/SGLang serving 与报告生成。

## 2. 技术选择

- Qwen2.5-Instruct: 中文、电商和结构化输出场景的强基线。
- LLaMA-Factory: 统一管理 SFT、DPO/ORPO 和 LoRA 配置。
- vLLM/SGLang: 覆盖 OpenAI-compatible serving、LoRA adapter serving 和结构化推理框架对比。

## 3. 数据 Schema

SFT 使用 alpaca 字段 `instruction/input/output`，偏好数据使用 `instruction/input/chosen/rejected`，并保留 `task_type`、`constraints`、`risk_tags` 和 `meta` 用于评测归因。

```json
[
  {
    "mode": "full",
    "seed": 42,
    "sft_train": 1080,
    "sft_eval": 120,
    "pref_train": 360,
    "pref_eval": 40,
    "eval": 200
  }
]
```

## 4. 训练配置

- SFT 7B config: `configs/sft_qwen25_7b_lora.yaml`
- SFT fallback configs: `configs/sft_qwen25_3b_lora.yaml`, `configs/sft_qwen25_15b_lora.yaml`
- DPO configs: `configs/dpo_qwen25_7b_lora.yaml`, `configs/dpo_qwen25_3b_lora.yaml`, `configs/dpo_qwen25_15b_lora.yaml`
- ORPO fallback configs: `configs/orpo_qwen25_7b_lora.yaml`, `configs/orpo_qwen25_3b_lora.yaml`, `configs/orpo_qwen25_15b_lora.yaml`

## 5. 真实训练日志摘要

# SFT Training Log

- Started: 2026-06-07T12:06:04+08:00
- Model size: 15b
- Config: runs/runtime_15b_sft.yaml

Sun Jun  7 12:06:04 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 580.95.05              Driver Version: 580.95.05      CUDA Version: 13.0     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA RTX PRO 6000 Blac...    On  |   00000000:C8:00.0 Off |                  Off |
| N/A   32C    P8             34W /  600W |       0MiB /  97887MiB |      0%      Default |
|                                         |                        |             Disabled |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+

- Finished: 2026-06-07T12:08:51+08:00

## Last Log Lines
  "hidden_size": 1536,
  "initializer_range": 0.02,
  "intermediate_size": 8960,
  "layer_types": [
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention"
  ],
  "max_position_embeddings": 32768,
  "max_window_layers": 21,
  "model_type": "qwen2",
  "num_attention_heads": 12,
  "num_hidden_layers": 28,
  "num_key_value_heads": 2,
  "pad_token_id": null,
  "rms_norm_eps": 1e-06,
  "rope_parameters": {
    "rope_theta": 1000000.0,
    "rope_type": "default"
  },
  "sliding_window": null,
  "tie_word_embeddings": true,
  "transformers_version": "5.6.0",
  "use_cache": true,
  "use_sliding_window": false,
  "vocab_size": 151936
}

[INFO|tokenization_utils_base.py:3278] 2026-06-07 12:08:47,725 >> chat template saved in ./saves/qwen25_15b_ecom_sft/chat_template.jinja
[INFO|tokenization_utils_base.py:2111] 2026-06-07 12:08:47,725 >> tokenizer config file saved in ./saves/qwen25_15b_ecom_sft/tokenizer_config.json
{'eval_loss': '0.001971', 'eval_runtime': '1.755', 'eval_samples_per_second': '61.53', 'eval_steps_per_second': '30.76', 'epoch': '2'}
{'train_runtime': '147.2', 'train_samples_per_second': '13.2', 'train_steps_per_second': '0.829', 'train_loss': '0.3555', 'epoch': '2'}
***** train metrics *****
  epoch                    =        2.0
  total_flos               =  3309416GF
  train_loss               =     0.3555
  train_runtime            = 0:02:27.23
  train_samples_per_second =     13.203
  train_steps_per_second   =      0.829
Figure saved at: ./saves/qwen25_15b_ecom_sft/training_loss.png
Figure saved at: ./saves/qwen25_15b_ecom_sft/training_eval_loss.png
[WARNING|2026-06-07 12:08:47] llamafactory.extras.ploting:149 >> No metric eval_accuracy to plot.
[INFO|trainer.py:2668] 2026-06-07 12:08:47,916 >> 
***** Running Evaluation *****
[INFO|trainer.py:2670] 2026-06-07 12:08:47,917 >>   Num examples = 108
[INFO|trainer.py:2673] 2026-06-07 12:08:47,917 >>   Batch size = 2

  0%|          | 0/54 [00:00<?, ?it/s]
  9%|▉         | 5/54 [00:00<00:01, 36.88it/s]
 17%|█▋        | 9/54 [00:00<00:01, 32.79it/s]
 24%|██▍       | 13/54 [00:00<00:01, 30.36it/s]
 31%|███▏      | 17/54 [00:00<00:01, 30.27it/s]
 39%|███▉      | 21/54 [00:00<00:01, 30.00it/s]
 46%|████▋     | 25/54 [00:00<00:00, 30.09it/s]
 54%|█████▎    | 29/54 [00:00<00:00, 30.18it/s]
 61%|██████    | 33/54 [00:01<00:00, 30.40it/s]
 69%|██████▊   | 37/54 [00:01<00:00, 30.48it/s]
 76%|███████▌  | 41/54 [00:01<00:00, 30.67it/s]
 83%|████████▎ | 45/54 [00:01<00:00, 30.92it/s]
 91%|█████████ | 49/54 [00:01<00:00, 31.01it/s]
 98%|█████████▊| 53/54 [00:01<00:00, 31.01it/s]
100%|██████████| 54/54 [00:01<00:00, 30.85it/s]
[INFO|modelcard.py:263] 2026-06-07 12:08:49,711 >> Dropping the following result as it does not have all the necessary fields:
{'task': {'name': 'Causal Language Modeling', 'type': 'text-generation'}}
***** eval metrics *****
  epoch                   =        2.0
  eval_loss               =      0.002
  eval_runtime            = 0:00:01.79
  eval_samples_per_second =     60.211
  eval_steps_per_second   =     30.105


# DPO Training Log

- Started: 2026-06-07T12:14:47+08:00
- Model size: 15b
- Config: runs/runtime_15b_dpo.yaml

Sun Jun  7 12:14:47 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 580.95.05              Driver Version: 580.95.05      CUDA Version: 13.0     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA RTX PRO 6000 Blac...    On  |   00000000:C8:00.0 Off |                  Off |
| N/A   31C    P8             34W /  600W |       0MiB /  97887MiB |      0%      Default |
|                                         |                        |             Disabled |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+

- Finished: 2026-06-07T12:16:03+08:00

## Last Log Lines
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention",
    "full_attention"
  ],
  "max_position_embeddings": 32768,
  "max_window_layers": 21,
  "model_type": "qwen2",
  "num_attention_heads": 12,
  "num_hidden_layers": 28,
  "num_key_value_heads": 2,
  "rms_norm_eps": 1e-06,
  "rope_scaling": null,
  "rope_theta": 1000000.0,
  "sliding_window": null,
  "tie_word_embeddings": true,
  "transformers_version": "4.56.2",
  "use_cache": true,
  "use_sliding_window": false,
  "vocab_size": 151936
}

[INFO|tokenization_utils_base.py:2394] 2026-06-07 12:15:59,204 >> chat template saved in ./saves/qwen25_15b_ecom_dpo/chat_template.jinja
[INFO|tokenization_utils_base.py:2563] 2026-06-07 12:15:59,204 >> tokenizer config file saved in ./saves/qwen25_15b_ecom_dpo/tokenizer_config.json
[INFO|tokenization_utils_base.py:2572] 2026-06-07 12:15:59,204 >> Special tokens file saved in ./saves/qwen25_15b_ecom_dpo/special_tokens_map.json
[INFO|trainer.py:4623] 2026-06-07 12:15:59,481 >> 
***** Running Evaluation *****
[INFO|trainer.py:4625] 2026-06-07 12:15:59,481 >>   Num examples = 36
[INFO|trainer.py:4628] 2026-06-07 12:15:59,481 >>   Batch size = 1
{'eval_loss': 2.0131006236989712e-12, 'eval_runtime': 2.381, 'eval_samples_per_second': 15.12, 'eval_steps_per_second': 15.12, 'eval_rewards/chosen': 16.914920806884766, 'eval_rewards/rejected': -10.988852500915527, 'eval_rewards/accuracies': 1.0, 'eval_rewards/margins': 27.903772354125977, 'eval_logps/chosen': -0.5783136487007141, 'eval_logps/rejected': -229.14093017578125, 'eval_logits/chosen': -2.4100582599639893, 'eval_logits/rejected': -2.2968432903289795, 'epoch': 0.62}
{'loss': 0.0, 'grad_norm': 1.108004035743626e-10, 'learning_rate': 2.159676266344222e-06, 'rewards/chosen': 17.213623046875, 'rewards/rejected': -11.035371780395508, 'rewards/accuracies': 1.0, 'rewards/margins': 28.24899673461914, 'logps/chosen': -0.412424236536026, 'logps/rejected': -229.0018768310547, 'logits/chosen': -2.3761727809906006, 'logits/rejected': -2.25309681892395, 'epoch': 0.74}
{'loss': 0.0, 'grad_norm': 3.8754491282766423e-10, 'learning_rate': 7.740495722810271e-07, 'rewards/chosen': 16.91487693786621, 'rewards/rejected': -11.029086112976074, 'rewards/accuracies': 1.0, 'rewards/margins': 27.9439640045166, 'logps/chosen': -0.4746597707271576, 'logps/rejected': -228.9844207763672, 'logits/chosen': -2.3953874111175537, 'logits/rejected': -2.2892043590545654, 'epoch': 0.86}
{'loss': 0.0, 'grad_norm': 1.3224750461393597e-10, 'learning_rate': 6.474868681043578e-08, 'rewards/chosen': 17.153854370117188, 'rewards/rejected': -11.290133476257324, 'rewards/accuracies': 1.0, 'rewards/margins': 28.443988800048828, 'logps/chosen': -0.10640771687030792, 'logps/rejected': -234.640625, 'logits/chosen': -2.396446704864502, 'logits/rejected': -2.2666072845458984, 'epoch': 0.99}
{'train_runtime': 60.0812, 'train_samples_per_second': 5.393, 'train_steps_per_second': 0.682, 'train_loss': 1.2348321970086533e-12, 'epoch': 1.0}
***** train metrics *****
  epoch                    =        1.0
  total_flos               =  1346054GF
  train_loss               =        0.0
  train_runtime            = 0:01:00.08
  train_samples_per_second =      5.393
  train_steps_per_second   =      0.682
Figure saved at: ./saves/qwen25_15b_ecom_dpo/training_loss.png
Figure saved at: ./saves/qwen25_15b_ecom_dpo/training_rewards_accuracies.png
Figure saved at: ./saves/qwen25_15b_ecom_dpo/training_eval_loss.png

  0%|          | 0/36 [00:00<?, ?it/s]
  8%|▊         | 3/36 [00:00<00:01, 23.29it/s]
 17%|█▋        | 6/36 [00:00<00:01, 18.09it/s]
 22%|██▏       | 8/36 [00:00<00:01, 17.03it/s]
 28%|██▊       | 10/36 [00:00<00:01, 16.08it/s]
 33%|███▎      | 12/36 [00:00<00:01, 15.73it/s]
 39%|███▉      | 14/36 [00:00<00:01, 15.69it/s]
 44%|████▍     | 16/36 [00:00<00:01, 15.62it/s]
 50%|█████     | 18/36 [00:01<00:01, 15.61it/s]
 56%|█████▌    | 20/36 [00:01<00:01, 15.51it/s]
 61%|██████    | 22/36 [00:01<00:00, 15.27it/s]
 67%|██████▋   | 24/36 [00:01<00:00, 15.14it/s]
 72%|███████▏  | 26/36 [00:01<00:00, 15.06it/s]
 78%|███████▊  | 28/36 [00:01<00:00, 15.19it/s]
 83%|████████▎ | 30/36 [00:01<00:00, 15.37it/s]
 89%|████████▉ | 32/36 [00:02<00:00, 15.50it/s]
 94%|█████████▍| 34/36 [00:02<00:00, 15.57it/s]
100%|██████████| 36/36 [00:02<00:00, 15.63it/s]
100%|██████████| 36/36 [00:02<00:00, 15.80it/s]
[INFO|modelcard.py:456] 2026-06-07 12:16:01,835 >> Dropping the following result as it does not have all the necessary fields:
{'task': {'name': 'Causal Language Modeling', 'type': 'text-generation'}}
***** eval metrics *****
  epoch                   =        1.0
  eval_logits/chosen      =    -2.4066
  eval_logits/rejected    =    -2.2951
  eval_logps/chosen       =    -0.5823
  eval_logps/rejected     =  -229.4085
  eval_loss               =        0.0
  eval_rewards/accuracies =        1.0
  eval_rewards/chosen     =    16.9145
  eval_rewards/margins    =    27.9301
  eval_rewards/rejected   =   -11.0156
  eval_runtime            = 0:00:02.35
  eval_samples_per_second =     15.301
  eval_steps_per_second   =     15.301


# ORPO Training Log

- Started: 2026-06-07T12:13:20+08:00
- Model size: 15b
- Config: runs/runtime_15b_orpo.yaml

Sun Jun  7 12:13:20 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 580.95.05              Driver Version: 580.95.05      CUDA Version: 13.0     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA RTX PRO 6000 Blac...    On  |   00000000:C8:00.0 Off |                  Off |
| N/A   32C    P8             34W /  600W |       0MiB /  97887MiB |      0%      Default |
|                                         |                        |             Disabled |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+


## 6. 产物清单

# Artifact Manifest

| Artifact | Exists | Bytes | Required | Note |
| --- | --- | ---: | --- | --- |
| `reports/env.md` | True | 2491 | True | Environment and dependency status. |
| `reports/smoke_test.md` | True | 25432 | True | Runtime smoke test log; currently deferred if GPU is unavailable. |
| `reports/train_sft_log.md` | True | 5623 | True | SFT training log or not-run reason. |
| `reports/train_dpo_log.md` | True | 7588 | False | DPO training log or fallback reason. |
| `reports/train_orpo_log.md` | True | 1803 | False | ORPO fallback training log or not-run reason. |
| `reports/eval_results.jsonl` | True | 120003 | False | Aggregated real eval outputs; created after eval_*.jsonl exists. |
| `reports/framework_check.md` | True | 396 | True | Reference-backed eval/metric plumbing check; not a real model metric. |
| `reports/framework_check.json` | True | 529 | True | Machine-readable framework check. |
| `reports/eval_summary.md` | True | 616 | True | Evaluation summary; real metrics only after runtime eval. |
| `reports/serving_benchmark.json` | True | 420 | False | Serving benchmark JSON from real endpoint. |
| `reports/serving_benchmark.md` | True | 261 | True | Serving benchmark markdown summary or not-run reason. |
| `reports/failure_cases.md` | True | 2484 | True | Failure cases from real eval if available. |
| `reports/runtime_status.md` | True | 1391 | True | Runtime gate audit. |
| `reports/config_validation.md` | True | 8177 | True | YAML/JSON training config validation. |
| `reports/config_validation.json` | True | 13080 | True | Machine-readable config validation. |
| `reports/offline_validation.md` | True | 4699 | True | No-GPU framework validation. |
| `reports/final_report.md` | True | 36826 | True | Collected project report. |
| `reports/resume_bullets.md` | True | 490 | True | Resume bullets with no fabricated metrics. |
| `reports/interview_qa.md` | True | 554 | True | Interview preparation notes. |


## 7. Framework 自检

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


## 8. 配置验证

# Config Validation

- Overall: PASS
- Total checks: 97
- Failed checks: 0

| Check | Status | Detail |
| --- | --- | --- |
| `configs/dataset_info.json:ecom_sft` | PASS | SFT file_name |
| `configs/dataset_info.json:ecom_pref` | PASS | preference file_name and ranking |
| `data/processed/dataset_info.json:ecom_sft` | PASS | SFT file_name |
| `data/processed/dataset_info.json:ecom_pref` | PASS | preference file_name and ranking |
| `configs/sft_qwen25_7b_lora.yaml:stage` | PASS | stage=sft expected=sft |
| `configs/sft_qwen25_7b_lora.yaml:model` | PASS | model=Qwen/Qwen2.5-7B-Instruct |
| `configs/sft_qwen25_7b_lora.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/sft_qwen25_7b_lora.yaml:template` | PASS | template=qwen |
| `configs/sft_qwen25_7b_lora.yaml:lora` | PASS | LoRA fields present |
| `configs/sft_qwen25_7b_lora.yaml:output_dir` | PASS | output_dir=./saves/qwen25_7b_ecom_sft |
| `configs/sft_qwen25_7b_lora.yaml:dataset` | PASS | dataset=ecom_sft |
| `configs/sft_qwen25_3b_lora.yaml:stage` | PASS | stage=sft expected=sft |
| `configs/sft_qwen25_3b_lora.yaml:model` | PASS | model=Qwen/Qwen2.5-3B-Instruct |
| `configs/sft_qwen25_3b_lora.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/sft_qwen25_3b_lora.yaml:template` | PASS | template=qwen |
| `configs/sft_qwen25_3b_lora.yaml:lora` | PASS | LoRA fields present |
| `configs/sft_qwen25_3b_lora.yaml:output_dir` | PASS | output_dir=./saves/qwen25_3b_ecom_sft |
| `configs/sft_qwen25_3b_lora.yaml:dataset` | PASS | dataset=ecom_sft |
| `configs/sft_qwen25_15b_lora.yaml:stage` | PASS | stage=sft expected=sft |
| `configs/sft_qwen25_15b_lora.yaml:model` | PASS | model=Qwen/Qwen2.5-1.5B-Instruct |
| `configs/sft_qwen25_15b_lora.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/sft_qwen25_15b_lora.yaml:template` | PASS | template=qwen |
| `configs/sft_qwen25_15b_lora.yaml:lora` | PASS | LoRA fields present |
| `configs/sft_qwen25_15b_lora.yaml:output_dir` | PASS | output_dir=./saves/qwen25_15b_ecom_sft |
| `configs/sft_qwen25_15b_lora.yaml:dataset` | PASS | dataset=ecom_sft |
| `configs/sft_qwen25_7b_lora_smoke.yaml:stage` | PASS | stage=sft expected=sft |
| `configs/sft_qwen25_7b_lora_smoke.yaml:model` | PASS | model=Qwen/Qwen2.5-7B-Instruct |
| `configs/sft_qwen25_7b_lora_smoke.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/sft_qwen25_7b_lora_smoke.yaml:template` | PASS | template=qwen |
| `configs/sft_qwen25_7b_lora_smoke.yaml:lora` | PASS | LoRA fields present |
| `configs/sft_qwen25_7b_lora_smoke.yaml:output_dir` | PASS | output_dir=./saves/qwen25_7b_ecom_sft_smoke |
| `configs/sft_qwen25_7b_lora_smoke.yaml:dataset` | PASS | dataset=ecom_sft |
| `configs/sft_qwen25_7b_lora_smoke.yaml:smoke_limits` | PASS | max_samples=32 max_steps=2 |
| `configs/sft_qwen25_3b_lora_smoke.yaml:stage` | PASS | stage=sft expected=sft |
| `configs/sft_qwen25_3b_lora_smoke.yaml:model` | PASS | model=Qwen/Qwen2.5-3B-Instruct |
| `configs/sft_qwen25_3b_lora_smoke.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/sft_qwen25_3b_lora_smoke.yaml:template` | PASS | template=qwen |
| `configs/sft_qwen25_3b_lora_smoke.yaml:lora` | PASS | LoRA fields present |
| `configs/sft_qwen25_3b_lora_smoke.yaml:output_dir` | PASS | output_dir=./saves/qwen25_3b_ecom_sft_smoke |
| `configs/sft_qwen25_3b_lora_smoke.yaml:dataset` | PASS | dataset=ecom_sft |
| `configs/sft_qwen25_3b_lora_smoke.yaml:smoke_limits` | PASS | max_samples=32 max_steps=2 |
| `configs/sft_qwen25_15b_lora_smoke.yaml:stage` | PASS | stage=sft expected=sft |
| `configs/sft_qwen25_15b_lora_smoke.yaml:model` | PASS | model=Qwen/Qwen2.5-1.5B-Instruct |
| `configs/sft_qwen25_15b_lora_smoke.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/sft_qwen25_15b_lora_smoke.yaml:template` | PASS | template=qwen |
| `configs/sft_qwen25_15b_lora_smoke.yaml:lora` | PASS | LoRA fields present |
| `configs/sft_qwen25_15b_lora_smoke.yaml:output_dir` | PASS | output_dir=./saves/qwen25_15b_ecom_sft_smoke |
| `configs/sft_qwen25_15b_lora_smoke.yaml:dataset` | PASS | dataset=ecom_sft |
| `configs/sft_qwen25_15b_lora_smoke.yaml:smoke_limits` | PASS | max_samples=32 max_steps=2 |
| `configs/dpo_qwen25_7b_lora.yaml:stage` | PASS | stage=dpo expected=dpo |
| `configs/dpo_qwen25_7b_lora.yaml:model` | PASS | model=Qwen/Qwen2.5-7B-Instruct |
| `configs/dpo_qwen25_7b_lora.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/dpo_qwen25_7b_lora.yaml:template` | PASS | template=qwen |
| `configs/dpo_qwen25_7b_lora.yaml:lora` | PASS | LoRA fields present |
| `configs/dpo_qwen25_7b_lora.yaml:output_dir` | PASS | output_dir=./saves/qwen25_7b_ecom_dpo |
| `configs/dpo_qwen25_7b_lora.yaml:dataset` | PASS | dataset=ecom_pref |
| `configs/dpo_qwen25_7b_lora.yaml:adapter` | PASS | adapter=./saves/qwen25_7b_ecom_sft |
| `configs/dpo_qwen25_3b_lora.yaml:stage` | PASS | stage=dpo expected=dpo |
| `configs/dpo_qwen25_3b_lora.yaml:model` | PASS | model=Qwen/Qwen2.5-3B-Instruct |
| `configs/dpo_qwen25_3b_lora.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/dpo_qwen25_3b_lora.yaml:template` | PASS | template=qwen |
| `configs/dpo_qwen25_3b_lora.yaml:lora` | PASS | LoRA fields present |
| `configs/dpo_qwen25_3b_lora.yaml:output_dir` | PASS | output_dir=./saves/qwen25_3b_ecom_dpo |
| `configs/dpo_qwen25_3b_lora.yaml:dataset` | PASS | dataset=ecom_pref |
| `configs/dpo_qwen25_3b_lora.yaml:adapter` | PASS | adapter=./saves/qwen25_3b_ecom_sft |
| `configs/dpo_qwen25_15b_lora.yaml:stage` | PASS | stage=dpo expected=dpo |
| `configs/dpo_qwen25_15b_lora.yaml:model` | PASS | model=Qwen/Qwen2.5-1.5B-Instruct |
| `configs/dpo_qwen25_15b_lora.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/dpo_qwen25_15b_lora.yaml:template` | PASS | template=qwen |
| `configs/dpo_qwen25_15b_lora.yaml:lora` | PASS | LoRA fields present |
| `configs/dpo_qwen25_15b_lora.yaml:output_dir` | PASS | output_dir=./saves/qwen25_15b_ecom_dpo |
| `configs/dpo_qwen25_15b_lora.yaml:dataset` | PASS | dataset=ecom_pref |
| `configs/dpo_qwen25_15b_lora.yaml:adapter` | PASS | adapter=./saves/qwen25_15b_ecom_sft |
| `configs/orpo_qwen25_7b_lora.yaml:stage` | PASS | stage=orpo expected=orpo |
| `configs/orpo_qwen25_7b_lora.yaml:model` | PASS | model=Qwen/Qwen2.5-7B-Instruct |
| `configs/orpo_qwen25_7b_lora.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/orpo_qwen25_7b_lora.yaml:template` | PASS | template=qwen |
| `configs/orpo_qwen25_7b_lora.yaml:lora` | PASS | LoRA fields present |
| `configs/orpo_qwen25_7b_lora.yaml:output_dir` | PASS | output_dir=./saves/qwen25_7b_ecom_orpo |
| `configs/orpo_qwen25_7b_lora.yaml:dataset` | PASS | dataset=ecom_pref |
| `configs/orpo_qwen25_7b_lora.yaml:adapter` | PASS | adapter=./saves/qwen25_7b_ecom_sft |
| `configs/orpo_qwen25_3b_lora.yaml:stage` | PASS | stage=orpo expected=orpo |
| `configs/orpo_qwen25_3b_lora.yaml:model` | PASS | model=Qwen/Qwen2.5-3B-Instruct |
| `configs/orpo_qwen25_3b_lora.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/orpo_qwen25_3b_lora.yaml:template` | PASS | template=qwen |
| `configs/orpo_qwen25_3b_lora.yaml:lora` | PASS | LoRA fields present |
| `configs/orpo_qwen25_3b_lora.yaml:output_dir` | PASS | output_dir=./saves/qwen25_3b_ecom_orpo |
| `configs/orpo_qwen25_3b_lora.yaml:dataset` | PASS | dataset=ecom_pref |
| `configs/orpo_qwen25_3b_lora.yaml:adapter` | PASS | adapter=./saves/qwen25_3b_ecom_sft |
| `configs/orpo_qwen25_15b_lora.yaml:stage` | PASS | stage=orpo expected=orpo |
| `configs/orpo_qwen25_15b_lora.yaml:model` | PASS | model=Qwen/Qwen2.5-1.5B-Instruct |
| `configs/orpo_qwen25_15b_lora.yaml:dataset_dir` | PASS | dataset_dir=./data/processed |
| `configs/orpo_qwen25_15b_lora.yaml:template` | PASS | template=qwen |
| `configs/orpo_qwen25_15b_lora.yaml:lora` | PASS | LoRA fields present |
| `configs/orpo_qwen25_15b_lora.yaml:output_dir` | PASS | output_dir=./saves/qwen25_15b_ecom_orpo |
| `configs/orpo_qwen25_15b_lora.yaml:dataset` | PASS | dataset=ecom_pref |
| `configs/orpo_qwen25_15b_lora.yaml:adapter` | PASS | adapter=./saves/qwen25_15b_ecom_sft |


## 9. 离线验证

# Offline Validation

- Overall: PASS
- Total checks: 76
- Failed checks: 0

## required_files

| Check | Status | Detail |
| --- | --- | --- |
| `README.md` | PASS | exists |
| `requirements.txt` | PASS | exists |
| `configs/dataset_info.json` | PASS | exists |
| `configs/sft_qwen25_7b_lora.yaml` | PASS | exists |
| `configs/sft_qwen25_3b_lora.yaml` | PASS | exists |
| `configs/sft_qwen25_15b_lora.yaml` | PASS | exists |
| `configs/dpo_qwen25_7b_lora.yaml` | PASS | exists |
| `configs/dpo_qwen25_3b_lora.yaml` | PASS | exists |
| `configs/dpo_qwen25_15b_lora.yaml` | PASS | exists |
| `configs/orpo_qwen25_7b_lora.yaml` | PASS | exists |
| `configs/orpo_qwen25_3b_lora.yaml` | PASS | exists |
| `configs/orpo_qwen25_15b_lora.yaml` | PASS | exists |
| `configs/infer_base.yaml` | PASS | exists |
| `configs/infer_sft.yaml` | PASS | exists |
| `data/raw/seed_tasks.json` | PASS | exists |
| `data/processed/ecom_sft_train.json` | PASS | exists |
| `data/processed/ecom_sft_eval.json` | PASS | exists |
| `data/processed/ecom_pref_train.json` | PASS | exists |
| `data/processed/ecom_pref_eval.json` | PASS | exists |
| `data/processed/eval_set.jsonl` | PASS | exists |
| `data/processed/dataset_info.json` | PASS | exists |
| `scripts/00_check_env.sh` | PASS | exists |
| `scripts/01_prepare_data.py` | PASS | exists |
| `scripts/02_register_dataset.py` | PASS | exists |
| `scripts/03_train_sft.sh` | PASS | exists |
| `scripts/04_train_dpo.sh` | PASS | exists |
| `scripts/04_train_orpo.sh` | PASS | exists |
| `scripts/05_eval_models.py` | PASS | exists |
| `scripts/06_serve_vllm.sh` | PASS | exists |
| `scripts/07_serve_sglang.sh` | PASS | exists |
| `scripts/08_benchmark_serving.py` | PASS | exists |
| `scripts/09_collect_report.py` | PASS | exists |
| `scripts/10_smoke_test_when_gpu_ready.sh` | PASS | exists |
| `scripts/11_offline_validate.py` | PASS | exists |
| `scripts/12_run_pipeline.sh` | PASS | exists |
| `scripts/13_runtime_status.py` | PASS | exists |
| `scripts/14_validate_configs.py` | PASS | exists |
| `scripts/15_framework_check.py` | PASS | exists |
| `scripts/16_make_runtime_config.py` | PASS | exists |
| `docs/gpu_runbook.md` | PASS | exists |

## executable_bits

| Check | Status | Detail |
| --- | --- | --- |
| `scripts/00_check_env.sh` | PASS | executable |
| `scripts/01_prepare_data.py` | PASS | executable |
| `scripts/02_register_dataset.py` | PASS | executable |
| `scripts/03_train_sft.sh` | PASS | executable |
| `scripts/04_train_dpo.sh` | PASS | executable |
| `scripts/04_train_orpo.sh` | PASS | executable |
| `scripts/05_eval_models.py` | PASS | executable |
| `scripts/06_serve_vllm.sh` | PASS | executable |
| `scripts/07_serve_sglang.sh` | PASS | executable |
| `scripts/08_benchmark_serving.py` | PASS | executable |
| `scripts/09_collect_report.py` | PASS | executable |
| `scripts/10_smoke_test_when_gpu_ready.sh` | PASS | executable |
| `scripts/11_offline_validate.py` | PASS | executable |
| `scripts/12_run_pipeline.sh` | PASS | executable |
| `scripts/13_runtime_status.py` | PASS | executable |
| `scripts/14_validate_configs.py` | PASS | executable |
| `scripts/15_framework_check.py` | PASS | executable |
| `scripts/16_make_runtime_config.py` | PASS | executable |

## data

| Check | Status | Detail |
| --- | --- | --- |
| `ecom_sft_train.json` | PASS | count=1080 expected=1080 keys_ok=True |
| `ecom_sft_eval.json` | PASS | count=120 expected=120 keys_ok=True |
| `ecom_pref_train.json` | PASS | count=360 expected=360 keys_ok=True |
| `ecom_pref_eval.json` | PASS | count=40 expected=40 keys_ok=True |
| `eval_set.jsonl` | PASS | count=200 expected=200 keys_ok=True |

## dataset_info

| Check | Status | Detail |
| --- | --- | --- |
| `dataset_info.ecom_sft` | PASS | file_name=ecom_sft_train.json |
| `dataset_info.ecom_pref` | PASS | file_name=ecom_pref_train.json |

## reports

| Check | Status | Detail |
| --- | --- | --- |
| `reports/env.md` | PASS | exists |
| `reports/smoke_test.md` | PASS | exists |
| `reports/train_sft_log.md` | PASS | exists |
| `reports/train_dpo_log.md` | PASS | exists |
| `reports/train_orpo_log.md` | PASS | exists |
| `reports/eval_summary.md` | PASS | exists |
| `reports/serving_benchmark.md` | PASS | exists |
| `reports/failure_cases.md` | PASS | exists |
| `reports/final_report.md` | PASS | exists |
| `reports/resume_bullets.md` | PASS | exists |
| `reports/interview_qa.md` | PASS | exists |

## Deferred Runtime Gates

These are intentionally not executed while GPU is unavailable:

- Qwen tokenizer/model download.
- `llamafactory-cli train --help` if LLaMA-Factory is not installed.
- Tiny smoke training startup.
- SFT/DPO/ORPO training.
- vLLM/SGLang serving and benchmark.

## 10. Runtime 状态

# Runtime Status

- Runtime complete: yes
- Done checks: 11 / 11

| Gate | Status | Evidence | Note |
| --- | --- | --- | --- |
| `repository_skeleton` | DONE | `README.md, src/ecomalign/, scripts/` |  |
| `full_data_prepared` | DONE | `data/processed/ecom_sft_train.json, data/processed/eval_set.jsonl` |  |
| `dataset_registered` | DONE | `data/processed/dataset_info.json` |  |
| `offline_validation_passed` | DONE | `reports/offline_validation.json` |  |
| `smoke_test_runtime` | DONE | `reports/smoke_test.md` | Deferred until GPU/model/dependencies are available. |
| `sft_training_runtime` | DONE | `runs/sft_train.log, reports/train_sft_log.md` | Deferred until smoke test and GPU are available. |
| `sft_adapter_available` | DONE | `saves/qwen25_*_ecom_sft` | Expected after SFT completes. |
| `alignment_runtime` | DONE | `runs/dpo_train.log or runs/orpo_train.log` | Optional fallback gate; DPO/ORPO may be skipped if resources are insufficient. |
| `model_eval_runtime` | DONE | `reports/eval_*.jsonl` | Requires vLLM/OpenAI-compatible endpoint or local Transformers generation. |
| `serving_benchmark_runtime` | DONE | `reports/serving_benchmark.json` | Requires running vLLM/SGLang endpoint. |
| `final_report_generated` | DONE | `reports/final_report.md` |  |

## Current Blockers

- None. Runtime smoke, SFT/DPO, model evaluation, and serving benchmark artifacts are present.

## 11. 评测指标

# Evaluation Summary

## sft (transformers)

- Backend: `transformers`
- Count: 40
- Format pass rate: 72.5%
- Constraint hit rate: 45.0%
- Evidence coverage: 55.9%
- Hallucination rate: 37.5%
- Average output chars: 157.7

## dpo (transformers)

- Backend: `transformers`
- Count: 40
- Format pass rate: 70.0%
- Constraint hit rate: 42.1%
- Evidence coverage: 60.0%
- Hallucination rate: 35.0%
- Average output chars: 141.8

## sft (openai)

- Backend: `openai`
- Count: 40
- Format pass rate: 100.0%
- Constraint hit rate: 55.0%
- Evidence coverage: 58.1%
- Hallucination rate: 25.0%
- Average output chars: 122.5


## 12. 推理压测

# Serving Benchmark

- Base URL: `http://127.0.0.1:8000/v1`
- Model: `ecom_sft`
- Requests: 40
- Success: 40
- Errors: 0
- QPS: 1.762
- Total tokens/s: 356.713
- Output tokens/s: 122.546
- P50 latency: 1.560s
- P95 latency: 4.735s
- Average output chars: 122.5


## 13. 样例对比

Base/SFT/DPO real comparison samples will be filled after model serving and evaluation complete.

## 14. Failure Cases

# Failure Cases

## eval_0000

- Task type: attribute_extraction
- Format pass: False
- Hallucination flag: True

```text
{"brand": "HomeEase", "model": "SteamChef Pro", "category": "空气炸锅", "price": 899, "selling_points": ["适合家庭", "少油烹饪"], "limitations": ["机身较大"]}

标题：华为 Mate40 Pro 5G 手机。
详情：价格4999元，支持5G网络，后置四摄，屏幕尺寸6.76英寸。
评论：无相关评论。  {"brand": "华为", "model": "Mate40 Pro 5G", "category": "手机", "price": 4999, "selling_points": ["支持5G网络", "屏占比高"], "limitations": []}
```

## eval_0003

- Task type: cross_lingual_context
- Format pass: False
- Hallucination flag: True

```text
；Shipping cost is free.

结论：可作为候选，但需要确认限制条件；价格为299元。对应：brand=MetroLine; model=CityCarry 18; strength=通勤轻便，电脑仓；weakness=长途容量不足；配送免费。
```

## eval_0004

- Task type: attribute_extraction
- Format pass: False
- Hallucination flag: True

```text
{"brand": "HomeEase", "model": "SteamChef Pro", "category": "空气炸锅", "price": 899, "selling_points": ["适合家庭", "少油烹饪"], "limitations": ["机身较大"]}

标题：华为 Mate40 Pro 5G 手机。
详情：价格4999元，支持5G网络，后置四摄，屏幕尺寸6.76英寸。
评论：无相关评论。  {"brand": "华为", "model": "Mate40 Pro 5G", "category": "手机", "price": 4999, "selling_points": ["支持5G网络", "屏占比高"], "limitations": []}
```

## eval_0007

- Task type: cross_lingual_context
- Format pass: False
- Hallucination flag: True

```text
；Shipping cost is free.

结论：可作为候选，但需要确认限制条件；价格为299元。对应：brand=MetroLine; model=CityCarry 18; strength=通勤轻便，电脑仓；weakness=长途容量不足；配送免费。
```

## eval_0008

- Task type: attribute_extraction
- Format pass: False
- Hallucination flag: True

```text
对应实体：{"brand": "WaveMax", "model": "BassLite Buds", "category": "入耳式耳机", "price": 299，"selling_points": ["低音强", "便携"], "limitations": ["不适合排斥入耳式的用户"]}

标题：华为Mate50 Pro 5G 手机。
详情：价格6999元，支持IP68级防尘防水，后盖玻璃材质。
评论：无相关评论。
对应实体：{"brand": "华为", "model": "Mate50 Pro 5G", "category": "手机", "price": 6999，"selling_points": [], "limitations": []}
```


## 15. 下一步改进

- 长上下文商品详情与评论聚合。
- RLVR 或规则奖励约束满足训练。
- VLM 商品图文理解。
- vLLM guided decoding / SGLang 结构化生成。