# MODEL_TYPE="Qwen"
# MODEL_PATH="/group/40048/zcharowang/Curiosity/Ckpt/Qwen/Detect_naive_sft4grpo_Swift/v0-20250911-103906/checkpoint-34"

# MODEL_TYPE="Qwen"
# MODEL_PATH="/group/40048/zcharowang/Curiosity/Ckpt/Qwen/Detect_curious_sft4grpo_Swift/v0-20250911-105955/checkpoint-34"

# MODEL_TYPE="Qwen"
# MODEL_PATH="/group/40048/zcharowang/Curiosity/Ckpt/Qwen/Detect_refined_sft4grpo_Swift/v0-20250911-112218/checkpoint-34"

# MODEL_TYPE="Qwen"
# MODEL_PATH="/group/40048/zcharowang/Curiosity/Ckpt/Qwen/Math_curious_sft4grpo_Swift/v0-20250911-151956/checkpoint-75"

# MODEL_TYPE="Llama"
# MODEL_PATH="/group/40048/zcharowang/Curiosity/Ckpt/Llama/Detect_curious_sft4grpo_Swift/v0-20250912-144047/checkpoint-34"

# MODEL_TYPE="Llama"
# MODEL_PATH="/group/40048/zcharowang/Curiosity/Ckpt/Llama/Math_curious_sft4grpo_Swift/v0-20250912-163233/checkpoint-75"

# MODEL_TYPE="Llama"
# MODEL_PATH="/group/40048/zcharowang/Curiosity/Ckpt/Llama/Math_naive_sft4grpo_Swift/v0-20250912-151159/checkpoint-75"

# MODEL_TYPE="Gemma"
# MODEL_PATH="/group/40048/zcharowang/Curiosity/Ckpt/Gemma/Math_curious_sft4grpo_Swift/v0-20250926-141340/checkpoint-50"

# MODEL_TYPE="Intern"
# MODEL_PATH="/group/40048/zcharowang/Curiosity/Ckpt/Intern/Math_curious_sft4grpo_Swift/v0-20250926-150423/checkpoint-150"

MODEL_TYPE="Qwen"
MODEL_PATH="/group/40048/zcharowang/Curiosity/Ckpt/Qwen/Math_naive_sft4grpo_Swift/v0-20250911-143725/checkpoint-75"

DATASET="Math"

TRAIN_METHOD="naive"

CUDA_VISIBLE_DEVICES=4,5,6,7 \
swift rlhf \
    --rlhf_type grpo \
    --model $MODEL_PATH \
    --dataset /group/40048/zcharowang/Curiosity/Data/Train/v2/${DATASET}_grpo.jsonl \
    --output_dir /group/40048/zcharowang/Curiosity/Ckpt/${MODEL_TYPE}/${DATASET}_${TRAIN_METHOD}_grpo_Swift \
    --external_plugins ./reward.py \
    --reward_funcs external_format_and_accuracy_reward\
    --split_dataset_ratio 0.1 \
    --train_type full \
    --attn_impl flash_attn \
    --max_length 10240 \
    --max_completion_length 2048 \
    --num_train_epochs 2 \
    --learning_rate 1e-5 \
    --per_device_train_batch_size 4 \
    --per_device_eval_batch_size 4 \
    --gradient_accumulation_steps 2 \
    --num_generations 4 \
    --save_steps 100 \
    --save_total_limit 2 \
    --logging_steps 1 \
    --warmup_ratio 0.05 \
    --dataloader_num_workers 4 \
    --temperature 1.0 \
    --top_p 0.85 \
    --log_completions true 