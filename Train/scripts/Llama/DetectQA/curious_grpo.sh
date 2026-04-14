CUDA_VISIBLE_DEVICES=6 \
SWANLAB_API_KEY=uIgaplJ4tijtn2Ho8IuFc \
MASTER_PORT=29601 \
swift rlhf \
    --rlhf_type grpo \
    --model /data2/whaoyu/Model/Meta/Llama3-8B-Instruct \
    --model_type llama3 \
    --external_plugins /data2/whaoyu/Curiosity/Train/reward.py \
    --reward_funcs external_format_and_accuracy_reward external_curiosity_reward external_length_reward \
    --train_type lora \
    --attn_impl flash_attn \
    --dataset /data2/whaoyu/Curiosity/Data/Detect_grpo.jsonl \
    --split_dataset_ratio 0.1 \
    --max_length 10240 \
    --max_completion_length 2048 \
    --num_train_epochs 1 \
    --learning_rate 1e-5 \
    --per_device_train_batch_size 8 \
    --per_device_eval_batch_size 8 \
    --gradient_accumulation_steps 2 \
    --num_generations 8 \
    --eval_steps 200 \
    --save_steps 200 \
    --save_total_limit 1 \
    --save_only_model true \
    --logging_steps 1 \
    --output_dir /data2/whaoyu/Curiosity/Ckpt/Llama/DetectQA_Curious_GRPO_Swift \
    --warmup_ratio 0.05 \
    --dataloader_num_workers 4 \
    --temperature 1.0 \
    --top_p 0.85 \
    --log_completions true \
    --system "You are a smart and professional detective. You are encouraged to add self-asking and self-answering questions when thinking, such as 'What if', 'Why', 'How' etc." \
    --gradient_checkpointing_kwargs '{"use_reentrant": false}' 