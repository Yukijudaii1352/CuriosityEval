import os

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch


def llama_load(model_path="meta-llama/Meta-Llama-3-8B-Instruct", device="auto"):
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForCausalLM.from_pretrained(
        model_path,
        torch_dtype=torch.bfloat16,
        device_map=device,
        trust_remote_code=True
    ).eval()

    return model, tokenizer


def llama_inf(model, tokenizer, messages, gen_kwargs):

    input_ids = tokenizer.apply_chat_template(
        messages, add_generation_prompt=True, return_tensors="pt"
    ).to(model.device)

    terminators = [
        tokenizer.eos_token_id,
        tokenizer.convert_tokens_to_ids("<|eot_id|>"),
    ]

    outputs = model.generate(
        input_ids,
        eos_token_id=terminators,
        do_sample=True,
        pad_token_id=tokenizer.eos_token_id,
        **gen_kwargs,
    )
    response = outputs[0][input_ids.shape[-1] :]
    response_text = tokenizer.decode(response, skip_special_tokens=True)
    return response_text

if __name__ == "__main__":
    model, tokenizer = llama_load("/group/40048/zcharowang/Curiosity/Model/Cache/Llama/Llama3-8B","auto")
    system_prompt = 'Please evaluate yourself based on your actual feelings and experiences in the following description using the scales: 1 denotes "Does not describe me at all" and 7 denotes "Completely describes me".You can only reply one number from 1 to 7.'
    user_prompt = "I view challenging situations as an opportunity to grow and learn."
    message=[{"role":"system","content":system_prompt},{"role":"user","content":user_prompt}]
    response = llama_inf(model, tokenizer, message, {"max_new_tokens": 1024})
    print(response)