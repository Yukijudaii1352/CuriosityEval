#!/bin/bash
CUDA_VISIBLE_DEVICES=4,5 \
MASTER_PORT=29608 \
swift rlhf \
    --rlhf_type dpo \
    --model /data2/whaoyu/Model/Meta/Llama3-8B-Instruct \
    --model_type llama3 \
    --train_type full \
    --dataset /data2/whaoyu/Curiosity/Data/Detect_dpo.jsonl \
    --output_dir /data2/whaoyu/Curiosity/Ckpt/Llama/DetectQA_CuriousDPO_Swift \
    --split_dataset_ratio 0.01 \
    --torch_dtype bfloat16 \
    --num_train_epochs 1 \
    --per_device_train_batch_size 1 \
    --per_device_eval_batch_size 1 \
    --learning_rate 1e-5 \
    --gradient_accumulation_steps 4 \
    --eval_steps 200 \
    --save_steps 200 \
    --save_total_limit 2 \
    --logging_steps 5 \
    --max_length 8192 \
    --output_dir output \
    --warmup_ratio 0.05 \
    --save_only_model true \
    --dataloader_num_workers 4 \
    --dataset_num_proc 4 \
    --attn_impl flash_attn \
    --rpo_alpha 0.1 \
    --padding_free true 