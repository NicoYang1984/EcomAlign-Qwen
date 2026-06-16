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
