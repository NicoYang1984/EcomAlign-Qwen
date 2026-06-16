# Smoke Test

- Started: 2026-06-07T12:04:57+08:00
- Model size: 1.5b
- Model name: /root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Config: runs/runtime_1.5b_sft_smoke.yaml


## Environment

```text
Wrote reports/env.md
```

## Prepare Smoke Data

```text
{
  "mode": "smoke",
  "seed": 42,
  "sft_train": 36,
  "sft_eval": 4,
  "pref_train": 18,
  "pref_eval": 2,
  "eval": 40
}
```

## Register Dataset

```text
Registered datasets in /root/workspace/EcomAlign-Qwen/data/processed/dataset_info.json
All registered data files exist.
```

## Tokenizer Load

```text
[14990]
```

## LLaMA-Factory Help

```text
usage: llamafactory-cli [-h] [--model_name_or_path MODEL_NAME_OR_PATH]
                        [--adapter_name_or_path ADAPTER_NAME_OR_PATH]
                        [--adapter_folder ADAPTER_FOLDER]
                        [--cache_dir CACHE_DIR]
                        [--use_fast_tokenizer [USE_FAST_TOKENIZER]]
                        [--no_use_fast_tokenizer]
                        [--resize_vocab [RESIZE_VOCAB]]
                        [--split_special_tokens [SPLIT_SPECIAL_TOKENS]]
                        [--add_tokens ADD_TOKENS]
                        [--add_special_tokens ADD_SPECIAL_TOKENS]
                        [--new_special_tokens_config NEW_SPECIAL_TOKENS_CONFIG]
                        [--init_special_tokens {noise_init,desc_init,desc_init_w_noise}]
                        [--model_revision MODEL_REVISION]
                        [--low_cpu_mem_usage [LOW_CPU_MEM_USAGE]]
                        [--no_low_cpu_mem_usage]
                        [--rope_scaling {linear,dynamic,yarn,llama3}]
                        [--flash_attn {auto,disabled,sdpa,fa2,fa3}]
                        [--shift_attn [SHIFT_ATTN]]
                        [--mixture_of_depths {convert,load}]
                        [--use_unsloth [USE_UNSLOTH]]
                        [--use_unsloth_gc [USE_UNSLOTH_GC]]
                        [--enable_liger_kernel [ENABLE_LIGER_KERNEL]]
                        [--moe_aux_loss_coef MOE_AUX_LOSS_COEF]
                        [--disable_gradient_checkpointing [DISABLE_GRADIENT_CHECKPOINTING]]
                        [--use_reentrant_gc [USE_REENTRANT_GC]]
                        [--no_use_reentrant_gc]
                        [--upcast_layernorm [UPCAST_LAYERNORM]]
                        [--upcast_lmhead_output [UPCAST_LMHEAD_OUTPUT]]
                        [--train_from_scratch [TRAIN_FROM_SCRATCH]]
                        [--infer_backend {huggingface,vllm,sglang}]
                        [--offload_folder OFFLOAD_FOLDER]
                        [--use_kv_cache [USE_KV_CACHE]] [--no_use_kv_cache]
                        [--use_v1_kernels [USE_V1_KERNELS]]
                        [--infer_dtype {auto,float16,bfloat16,float32}]
                        [--hf_hub_token HF_HUB_TOKEN]
                        [--ms_hub_token MS_HUB_TOKEN]
                        [--om_hub_token OM_HUB_TOKEN]
                        [--print_param_status [PRINT_PARAM_STATUS]]
                        [--trust_remote_code [TRUST_REMOTE_CODE]]
                        [--quantization_method {bnb,gptq,awq,aqlm,quanto,eetq,hqq,mxfp4,fp8}]
```

## Tiny SFT Startup

```text
[transformers] warmup_ratio is deprecated and will be removed in v5.2. Use `warmup_steps` instead.
[INFO|2026-06-07 12:05:10] llamafactory.hparams.parser:523 >> Process rank: 0, world size: 1, device: cuda:0, distributed training: False, compute dtype: torch.bfloat16
[INFO|configuration_utils.py:769] 2026-06-07 12:05:10,351 >> loading configuration file /root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306/config.json
[INFO|configuration_utils.py:847] 2026-06-07 12:05:10,354 >> Model config Qwen2Config {
  "architectures": [
    "Qwen2ForCausalLM"
  ],
  "attention_dropout": 0.0,
  "bos_token_id": 151643,
  "dtype": "bfloat16",
  "eos_token_id": 151645,
  "hidden_act": "silu",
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

[INFO|configuration_utils.py:769] 2026-06-07 12:05:10,610 >> loading configuration file /root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306/config.json
[INFO|configuration_utils.py:847] 2026-06-07 12:05:10,611 >> Model config Qwen2Config {
  "architectures": [
    "Qwen2ForCausalLM"
  ],
  "attention_dropout": 0.0,
  "bos_token_id": 151643,
  "dtype": "bfloat16",
  "eos_token_id": 151645,
  "hidden_act": "silu",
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

[INFO|configuration_utils.py:769] 2026-06-07 12:05:10,611 >> loading configuration file /root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306/config.json
[INFO|configuration_utils.py:847] 2026-06-07 12:05:10,612 >> Model config Qwen2Config {
  "architectures": [
    "Qwen2ForCausalLM"
  ],
  "attention_dropout": 0.0,
  "bos_token_id": 151643,
  "dtype": "bfloat16",
  "eos_token_id": 151645,
  "hidden_act": "silu",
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

[INFO|2026-06-07 12:05:10] llamafactory.data.loader:144 >> Loading dataset ecom_sft_train.json...
Generating train split: 0 examples [00:00, ? examples/s]Generating train split: 36 examples [00:00, 3381.82 examples/s]
Converting format of dataset:   0%|          | 0/32 [00:00<?, ? examples/s]Converting format of dataset: 100%|██████████| 32/32 [00:00<00:00, 6078.43 examples/s]
Running tokenizer on dataset:   0%|          | 0/32 [00:00<?, ? examples/s]Running tokenizer on dataset: 100%|██████████| 32/32 [00:00<00:00, 1512.70 examples/s]
[INFO|configuration_utils.py:769] 2026-06-07 12:05:13,246 >> loading configuration file /root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306/config.json
[INFO|configuration_utils.py:847] 2026-06-07 12:05:13,247 >> Model config Qwen2Config {
  "architectures": [
    "Qwen2ForCausalLM"
  ],
  "attention_dropout": 0.0,
  "bos_token_id": 151643,
  "dtype": "bfloat16",
  "eos_token_id": 151645,
  "hidden_act": "silu",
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

training example:
input_ids:
[151644, 8948, 198, 2610, 525, 1207, 16948, 11, 3465, 553, 54364, 14817, 13, 1446, 525, 264, 10950, 17847, 13, 151645, 198, 151644, 872, 198, 45181, 45943, 60396, 5373, 89656, 33108, 85641, 15946, 118797, 100135, 5373, 108107, 5373, 106453, 5373, 99615, 27442, 5373, 104108, 76095, 3837, 66017, 5370, 8997, 60396, 5122, 51682, 5974, 35953, 43844, 425, 27988, 34369, 98, 100229, 28330, 110883, 8997, 89656, 5122, 97480, 17, 24, 24, 23305, 3837, 102533, 17254, 100229, 28330, 3837, 99457, 101793, 105063, 99457, 101793, 3837, 115523, 18, 15, 92536, 3837, 106435, 3298, 55, 19, 8997, 85641, 5122, 20002, 104496, 99285, 78685, 99193, 3837, 106884, 102468, 110334, 115189, 17254, 100229, 106158, 20002, 1773, 151645, 198, 151644, 77091, 198, 515, 220, 330, 13473, 788, 330, 51682, 5974, 756, 220, 330, 2528, 788, 330, 33, 395, 43844, 425, 27988, 756, 220, 330, 5471, 788, 330, 17254, 100229, 28330, 110883, 756, 220, 330, 6555, 788, 220, 17, 24, 24, 345, 220, 330, 37737, 12928, 788, 4383, 99285, 78685, 99193, 497, 330, 99364, 100914, 8097, 220, 330, 73168, 788, 4383, 110334, 115189, 17254, 100229, 106158, 20002, 7026, 92, 151645, 198]
inputs:
<|im_start|>system
You are Qwen, created by Alibaba Cloud. You are a helpful assistant.<|im_end|>
<|im_start|>user
从商品标题、详情和评论中抽取品牌、型号、规格、卖点、限制条件，输出JSON。
标题：WaveMax BassLite Buds 入耳式耳机。
详情：价格299元，形态入耳式，降噪混合降噪，续航30小时，防水IPX4。
评论：用户提到低音强，但也反馈不适合排斥入耳式的用户。<|im_end|>
<|im_start|>assistant
{
  "brand": "WaveMax",
  "model": "BassLite Buds",
  "category": "入耳式耳机",
  "price": 299,
  "selling_points": ["低音强", "便携"],
  "limitations": ["不适合排斥入耳式的用户"]
}<|im_end|>

label_ids:
[-100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, -100, 515, 220, 330, 13473, 788, 330, 51682, 5974, 756, 220, 330, 2528, 788, 330, 33, 395, 43844, 425, 27988, 756, 220, 330, 5471, 788, 330, 17254, 100229, 28330, 110883, 756, 220, 330, 6555, 788, 220, 17, 24, 24, 345, 220, 330, 37737, 12928, 788, 4383, 99285, 78685, 99193, 497, 330, 99364, 100914, 8097, 220, 330, 73168, 788, 4383, 110334, 115189, 17254, 100229, 106158, 20002, 7026, 92, 151645, 198]
labels:
{
  "brand": "WaveMax",
  "model": "BassLite Buds",
  "category": "入耳式耳机",
  "price": 299,
  "selling_points": ["低音强", "便携"],
  "limitations": ["不适合排斥入耳式的用户"]
}<|im_end|>

[INFO|2026-06-07 12:05:13] llamafactory.model.model_utils.kv_cache:144 >> KV cache is disabled during training.
[INFO|modeling_utils.py:748] 2026-06-07 12:05:13,699 >> loading weights file /root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306/model.safetensors
[INFO|modeling_utils.py:821] 2026-06-07 12:05:13,699 >> Will use dtype=torch.bfloat16 as defined in model's config object
[INFO|configuration_utils.py:1027] 2026-06-07 12:05:13,699 >> Generate config GenerationConfig {
  "bos_token_id": 151643,
  "eos_token_id": 151645,
  "output_attentions": false,
  "output_hidden_states": false,
  "use_cache": false
}

Loading weights:   0%|          | 0/338 [00:00<?, ?it/s]Loading weights:   0%|          | 1/338 [00:00<02:02,  2.75it/s]Loading weights:   3%|▎         | 11/338 [00:00<00:11, 28.73it/s]Loading weights:   8%|▊         | 28/338 [00:00<00:04, 66.68it/s]Loading weights:  12%|█▏        | 41/338 [00:00<00:03, 79.70it/s]Loading weights:  17%|█▋        | 59/338 [00:00<00:02, 103.40it/s]Loading weights:  22%|██▏       | 76/338 [00:00<00:02, 110.81it/s]Loading weights:  28%|██▊       | 96/338 [00:01<00:01, 123.23it/s]Loading weights:  33%|███▎      | 110/338 [00:01<00:01, 117.90it/s]Loading weights:  36%|███▋      | 123/338 [00:01<00:01, 113.76it/s]Loading weights:  40%|███▉      | 135/338 [00:01<00:01, 114.13it/s]Loading weights:  44%|████▍     | 149/338 [00:01<00:01, 113.09it/s]Loading weights:  50%|████▉     | 168/338 [00:01<00:01, 131.43it/s]Loading weights:  54%|█████▍    | 182/338 [00:01<00:01, 131.52it/s]Loading weights:  58%|█████▊    | 196/338 [00:01<00:01, 116.46it/s]Loading weights:  63%|██████▎   | 214/338 [00:02<00:00, 125.73it/s]Loading weights:  67%|██████▋   | 228/338 [00:02<00:00, 121.98it/s]Loading weights:  72%|███████▏  | 244/338 [00:02<00:00, 123.36it/s]Loading weights:  77%|███████▋  | 259/338 [00:02<00:00, 129.57it/s]Loading weights:  81%|████████  | 274/338 [00:02<00:00, 128.28it/s]Loading weights:  86%|████████▌ | 290/338 [00:02<00:00, 132.77it/s]Loading weights:  90%|████████▉ | 304/338 [00:02<00:00, 117.23it/s]Loading weights:  96%|█████████▌| 323/338 [00:02<00:00, 135.04it/s]Loading weights: 100%|██████████| 338/338 [00:02<00:00, 113.02it/s]
[INFO|configuration_utils.py:978] 2026-06-07 12:05:16,905 >> loading configuration file /root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306/generation_config.json
[INFO|configuration_utils.py:1027] 2026-06-07 12:05:16,905 >> Generate config GenerationConfig {
  "bos_token_id": 151643,
  "do_sample": true,
  "eos_token_id": [
    151645,
    151643
  ],
  "pad_token_id": 151643,
  "repetition_penalty": 1.1,
  "temperature": 0.7,
  "top_k": 20,
  "top_p": 0.8
}

[INFO|dynamic_module_utils.py:406] 2026-06-07 12:05:16,906 >> Could not locate the custom_generate/generate.py inside /root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306.
[INFO|2026-06-07 12:05:16] llamafactory.model.model_utils.checkpointing:144 >> Gradient checkpointing enabled.
[INFO|2026-06-07 12:05:16] llamafactory.model.model_utils.attention:144 >> Using torch SDPA for faster training and inference.
[INFO|2026-06-07 12:05:16] llamafactory.model.adapter:144 >> Upcasting trainable params to float32.
[INFO|2026-06-07 12:05:16] llamafactory.model.adapter:144 >> Fine-tuning method: LoRA
[INFO|2026-06-07 12:05:16] llamafactory.model.model_utils.misc:144 >> Found linear modules: o_proj,gate_proj,q_proj,up_proj,v_proj,down_proj,k_proj
[INFO|2026-06-07 12:05:18] llamafactory.model.loader:144 >> trainable params: 9,232,384 || all params: 1,552,946,688 || trainable%: 0.5945
[INFO|trainer.py:680] 2026-06-07 12:05:18,383 >> max_steps is given, it will override any value given in num_train_epochs
[WARNING|trainer_utils.py:1238] 2026-06-07 12:05:18,383 >> The tokenizer has new PAD/BOS/EOS tokens that differ from the model config and generation config. The model config and generation config were aligned accordingly, being updated with the tokenizer's values. Updated tokens: {'bos_token_id': None, 'pad_token_id': 151643}.
[INFO|trainer.py:1469] 2026-06-07 12:05:18,625 >> ***** Running training *****
[INFO|trainer.py:1470] 2026-06-07 12:05:18,625 >>   Num examples = 32
[INFO|trainer.py:1471] 2026-06-07 12:05:18,625 >>   Num Epochs = 1
[INFO|trainer.py:1472] 2026-06-07 12:05:18,625 >>   Num update steps per epoch = 32
[INFO|trainer.py:1473] 2026-06-07 12:05:18,625 >>   Instantaneous batch size per device = 1
[INFO|trainer.py:1476] 2026-06-07 12:05:18,625 >>   Total train batch size (w. parallel, distributed & accumulation) = 1
[INFO|trainer.py:1477] 2026-06-07 12:05:18,625 >>   Gradient Accumulation steps = 1
[INFO|trainer.py:1478] 2026-06-07 12:05:18,625 >>   Total optimization steps = 2
[INFO|trainer.py:1479] 2026-06-07 12:05:18,627 >>   Number of trainable parameters = 9,232,384
  0%|          | 0/2 [00:00<?, ?it/s] 50%|█████     | 1/2 [00:00<00:00,  1.37it/s]                                              50%|█████     | 1/2 [00:00<00:00,  1.37it/s]100%|██████████| 2/2 [00:00<00:00,  2.51it/s]                                             100%|██████████| 2/2 [00:00<00:00,  2.51it/s][INFO|trainer.py:3815] 2026-06-07 12:05:19,527 >> Saving model checkpoint to ./saves/qwen25_15b_ecom_sft_smoke/checkpoint-2
[INFO|configuration_utils.py:769] 2026-06-07 12:05:19,541 >> loading configuration file /root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306/config.json
[INFO|configuration_utils.py:847] 2026-06-07 12:05:19,542 >> Model config Qwen2Config {
  "architectures": [
    "Qwen2ForCausalLM"
  ],
  "attention_dropout": 0.0,
  "bos_token_id": 151643,
  "dtype": "bfloat16",
  "eos_token_id": 151645,
  "hidden_act": "silu",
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

[INFO|tokenization_utils_base.py:3278] 2026-06-07 12:05:19,590 >> chat template saved in ./saves/qwen25_15b_ecom_sft_smoke/checkpoint-2/chat_template.jinja
[INFO|tokenization_utils_base.py:2111] 2026-06-07 12:05:19,591 >> tokenizer config file saved in ./saves/qwen25_15b_ecom_sft_smoke/checkpoint-2/tokenizer_config.json
[INFO|trainer.py:1823] 2026-06-07 12:05:19,667 >> 

Training completed. Do not forget to share your model on huggingface.co/models =)


                                             100%|██████████| 2/2 [00:01<00:00,  2.51it/s]100%|██████████| 2/2 [00:01<00:00,  1.92it/s]
[INFO|trainer.py:3815] 2026-06-07 12:05:19,669 >> Saving model checkpoint to ./saves/qwen25_15b_ecom_sft_smoke
[INFO|configuration_utils.py:769] 2026-06-07 12:05:19,683 >> loading configuration file /root/autodl-tmp/models/hf_hub/models--Qwen--Qwen2.5-1.5B-Instruct/snapshots/989aa7980e4cf806f80c7fef2b1adb7bc71aa306/config.json
[INFO|configuration_utils.py:847] 2026-06-07 12:05:19,684 >> Model config Qwen2Config {
  "architectures": [
    "Qwen2ForCausalLM"
  ],
  "attention_dropout": 0.0,
  "bos_token_id": 151643,
  "dtype": "bfloat16",
  "eos_token_id": 151645,
  "hidden_act": "silu",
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

[INFO|tokenization_utils_base.py:3278] 2026-06-07 12:05:19,726 >> chat template saved in ./saves/qwen25_15b_ecom_sft_smoke/chat_template.jinja
[INFO|tokenization_utils_base.py:2111] 2026-06-07 12:05:19,726 >> tokenizer config file saved in ./saves/qwen25_15b_ecom_sft_smoke/tokenizer_config.json
[INFO|modelcard.py:263] 2026-06-07 12:05:19,788 >> Dropping the following result as it does not have all the necessary fields:
{'task': {'name': 'Causal Language Modeling', 'type': 'text-generation'}}
{'loss': '2.754', 'grad_norm': '2.482', 'learning_rate': '5e-05', 'epoch': '0.03125'}
{'loss': '2.144', 'grad_norm': '2.13', 'learning_rate': '2.5e-05', 'epoch': '0.0625'}
{'train_runtime': '1.04', 'train_samples_per_second': '1.922', 'train_steps_per_second': '1.922', 'train_loss': '2.449', 'epoch': '0.0625'}
***** train metrics *****
  epoch                    =     0.0625
  total_flos               =     3244GF
  train_loss               =     2.4494
  train_runtime            = 0:00:01.04
  train_samples_per_second =      1.922
  train_steps_per_second   =      1.922
```

## Reference Eval Script Check

```text
{
  "count": 5,
  "format_pass_rate": 1.0,
  "constraint_hit_rate": 0.6333333333333333,
  "evidence_coverage": 0.55,
  "hallucination_rate": 0.2,
  "length_stats": {
    "count": 5,
    "avg_chars": 128.2,
    "min_chars": 101.0,
    "max_chars": 156.0
  }
}
```

- Finished: 2026-06-07T12:05:20+08:00

Smoke test completed. The reference eval step validates JSONL generation and metric plumbing only; it is not a real model result.
