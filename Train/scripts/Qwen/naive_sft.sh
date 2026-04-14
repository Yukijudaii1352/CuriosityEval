MODEL_PATH="/group/40048/zcharowang/PretrainedModel/Qwen/Qwen2.5-7B"
DATASET="Detect"

swift sft \
    --model $MODEL_PATH \
    --train_type full \
    --dataset /group/40048/zcharowang/Curiosity/Data/Train/v2/${DATASET}_naive_sft.jsonl \
    --output_dir /group/40048/zcharowang/Curiosity/Ckpt/Qwen/${DATASET}_NaiveSFT4GRPO_Swift \
    --dataset_shuffle false \
    --split_dataset_ratio 0.7 \
    --num_train_epochs 1 \
    --per_device_train_batch_size 4 \
    --per_device_eval_batch_size 4 \
    --gradient_accumulation_steps 4 \
    --learning_rate 1e-5 \
    --attn_impl flash_attn \
    --split_dataset_ratio 0.1 \
    --eval_steps 50 \
    --save_steps 50 \
    --save_total_limit 2 \
    --save_only_model true \
    --logging_steps 5


swift sft \
    --model $MODEL_PATH \
    --train_type full \
    --dataset /group/40048/zcharowang/Curiosity/Data/Train/v2/${DATASET}_naive_sft.jsonl \
    --output_dir /group/40048/zcharowang/Curiosity/Ckpt/Qwen/${DATASET}_NaiveSFT_Swift \
    --num_train_epochs 1 \
    --per_device_train_batch_size 4 \
    --per_device_eval_batch_size 4 \
    --gradient_accumulation_steps 4 \
    --learning_rate 1e-5 \
    --attn_impl flash_attn \
    --split_dataset_ratio 0.1 \
    --eval_steps 200 \
    --save_steps 200 \
    --save_total_limit 2 \
    --save_only_model true \
    --logging_steps 5