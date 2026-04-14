# MODEL_TYPE="Qwen"
# MODEL_PATH="/group/40048/zcharowang/PretrainedModel/Qwen/Qwen2.5-7B"

# MODEL_TYPE="Llama"
# MODEL_PATH="/group/40048/zcharowang/PretrainedModel/Llama/Llama3-8B"

# MODEL_TYPE="Gemma"
# MODEL_PATH="/group/40048/zcharowang/PretrainedModel/Gemma/Gemma3-12B"

# MODEL_TYPE="Intern"
# MODEL_PATH="/group/40048/zcharowang/PretrainedModel/Intern/InternLM3-8B"

# MODEL_TYPE="Qwen32"
# MODEL_PATH="/group/40048/zcharowang/PretrainedModel/Qwen/Qwen2.5-32B"

DATASET="Math"

TRAIN_METHOD="curious"

swift sft \
    --model $MODEL_PATH \
    --train_type full \
    --dataset /group/40048/zcharowang/Curiosity/Data/Train/v2/${DATASET}_${TRAIN_METHOD}_sft.jsonl \
    --output_dir /group/40048/zcharowang/Curiosity/Ckpt/${MODEL_TYPE}/${DATASET}_${TRAIN_METHOD}_sft4grpo_Swift \
    --dataset_shuffle false \
    --split_dataset_ratio 0.7 \
    --num_train_epochs 1 \
    --per_device_train_batch_size 2 \
    --per_device_eval_batch_size 4 \
    --gradient_accumulation_steps 4 \
    --learning_rate 1e-5 \
    --attn_impl flash_attn \
    --eval_steps 50 \
    --save_steps 50 \
    --save_total_limit 2 \
    --save_only_model true \
    --logging_steps 1


swift sft \
    --model $MODEL_PATH \
    --train_type full \
    --dataset /group/40048/zcharowang/Curiosity/Data/Train/v2/${DATASET}_${TRAIN_METHOD}_sft.jsonl \
    --output_dir /group/40048/zcharowang/Curiosity/Ckpt/${MODEL_TYPE}/${DATASET}_${TRAIN_METHOD}_sft_Swift \
    --num_train_epochs 1 \
    --per_device_train_batch_size 2 \
    --per_device_eval_batch_size 4 \
    --gradient_accumulation_steps 4 \
    --learning_rate 1e-5 \
    --attn_impl flash_attn \
    --split_dataset_ratio 0.1 \
    --eval_steps 200 \
    --save_steps 200 \
    --save_total_limit 2 \
    --save_only_model true \
    --logging_steps 1