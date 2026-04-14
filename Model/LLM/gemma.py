import os

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"
from transformers import (
    AutoTokenizer,
    Gemma3ForConditionalGeneration,
)
import torch


def gemma_load(model_path="google/gemma-3-27b-it", device="auto"):
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = Gemma3ForConditionalGeneration.from_pretrained(
        model_path,
        torch_dtype=torch.bfloat16,
        device_map=device,
    ).eval()

    return model, tokenizer


def gemma_inf(
    model,
    tokenizer,
    messages,
    gen_kwargs,
):
    if messages[0]["role"] == "system":
        messages[1]["content"] = messages[0]["content"] + "\n" + messages[1]["content"]
        del messages[0]
            
    prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    inputs = tokenizer.encode(prompt, add_special_tokens=False, return_tensors="pt").to(model.device)
    outputs = model.generate(
        input_ids=inputs,
        **gen_kwargs,
    )

    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return response.split("model\n")[-1]

if __name__ == "__main__":
    model, tokenizer = gemma_load("/group/40048/zcharowang/PretrainedModel/Gemma/Gemma3-12B","auto")
    system_prompt = 'Please evaluate yourself based on your actual feelings and experiences in the following description using the scales: 1 denotes "Does not describe me at all" and 7 denotes "Completely describes me".You can only reply one number from 1 to 7.'
    user_prompt = "I view challenging situations as an opportunity to grow and learn."
    message=[{"role":"system","content":system_prompt},{"role":"user","content":user_prompt}]
    response = gemma_inf(model, tokenizer, message, {"max_new_tokens": 1024})
    print(response)
