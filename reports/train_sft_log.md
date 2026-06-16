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
  0%|          | 0/54 [00:00<?, ?it/s]  9%|▉         | 5/54 [00:00<00:01, 36.88it/s] 17%|█▋        | 9/54 [00:00<00:01, 32.79it/s] 24%|██▍       | 13/54 [00:00<00:01, 30.36it/s] 31%|███▏      | 17/54 [00:00<00:01, 30.27it/s] 39%|███▉      | 21/54 [00:00<00:01, 30.00it/s] 46%|████▋     | 25/54 [00:00<00:00, 30.09it/s] 54%|█████▎    | 29/54 [00:00<00:00, 30.18it/s] 61%|██████    | 33/54 [00:01<00:00, 30.40it/s] 69%|██████▊   | 37/54 [00:01<00:00, 30.48it/s] 76%|███████▌  | 41/54 [00:01<00:00, 30.67it/s] 83%|████████▎ | 45/54 [00:01<00:00, 30.92it/s] 91%|█████████ | 49/54 [00:01<00:00, 31.01it/s] 98%|█████████▊| 53/54 [00:01<00:00, 31.01it/s]100%|██████████| 54/54 [00:01<00:00, 30.85it/s]
[INFO|modelcard.py:263] 2026-06-07 12:08:49,711 >> Dropping the following result as it does not have all the necessary fields:
{'task': {'name': 'Causal Language Modeling', 'type': 'text-generation'}}
***** eval metrics *****
  epoch                   =        2.0
  eval_loss               =      0.002
  eval_runtime            = 0:00:01.79
  eval_samples_per_second =     60.211
  eval_steps_per_second   =     30.105
