CUDA_VISIBLE_DEVICES=6 \
SWANLAB_API_KEY=uIgaplJ4tijtn2Ho8IuFc \
swift sft \
    --model /data2/whaoyu/Model/Meta/Llama3-8B-Instruct \
    --model_type llama3 \
    --train_type full \
    --dataset /data2/whaoyu/Curiosity/Data/Detect_naive_sft.jsonl \
    --output_dir /data2/whaoyu/Curiosity/Ckpt/Llama/DetectQA_NaiveSFT_Swift \
    --num_train_epochs 1 \
    --per_device_train_batch_size 1 \
    --learning_rate 1e-5 \
    --attn_impl flash_attn \
    --gradient_accumulation_steps 4 \
    --split_dataset_ratio 0.1 \
    --num_train_epochs 3 \
    --eval_steps 200 \
    --save_steps 200 \
    --save_total_limit 2 \
    --save_only_model true \
    --logging_steps 1 \