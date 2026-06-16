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
  0%|          | 0/36 [00:00<?, ?it/s]  8%|▊         | 3/36 [00:00<00:01, 23.29it/s] 17%|█▋        | 6/36 [00:00<00:01, 18.09it/s] 22%|██▏       | 8/36 [00:00<00:01, 17.03it/s] 28%|██▊       | 10/36 [00:00<00:01, 16.08it/s] 33%|███▎      | 12/36 [00:00<00:01, 15.73it/s] 39%|███▉      | 14/36 [00:00<00:01, 15.69it/s] 44%|████▍     | 16/36 [00:00<00:01, 15.62it/s] 50%|█████     | 18/36 [00:01<00:01, 15.61it/s] 56%|█████▌    | 20/36 [00:01<00:01, 15.51it/s] 61%|██████    | 22/36 [00:01<00:00, 15.27it/s] 67%|██████▋   | 24/36 [00:01<00:00, 15.14it/s] 72%|███████▏  | 26/36 [00:01<00:00, 15.06it/s] 78%|███████▊  | 28/36 [00:01<00:00, 15.19it/s] 83%|████████▎ | 30/36 [00:01<00:00, 15.37it/s] 89%|████████▉ | 32/36 [00:02<00:00, 15.50it/s] 94%|█████████▍| 34/36 [00:02<00:00, 15.57it/s]100%|██████████| 36/36 [00:02<00:00, 15.63it/s]100%|██████████| 36/36 [00:02<00:00, 15.80it/s]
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
