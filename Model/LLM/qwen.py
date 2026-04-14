
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
)


def qwen_load(model_path="Qwen/Qwen2.5-7B-Instruct", device="auto"):
    model = AutoModelForCausalLM.from_pretrained(
        model_path, torch_dtype="auto", device_map=device,trust_remote_code=True,
    ).eval()
    tokenizer = AutoTokenizer.from_pretrained(model_path)

    return model, tokenizer


def qwen_inf(model, tokenizer, messages, gen_kwargs):

    text = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True
    )
    model_inputs = tokenizer([text], return_tensors="pt").to(model.device)

    generated_ids = model.generate(
        **model_inputs, **gen_kwargs
    )
    generated_ids = [
        output_ids[len(input_ids) :]
        for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
    ]

    response = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]
    return response


if __name__ == "__main__":
    model, tokenizer = qwen_load("/group/40048/zcharowang/Curiosity/Model/Cache/Qwen/Qwen3-8B","auto")
    system_prompt = 'Please evaluate yourself based on your actual feelings and experiences in the following description using the scales: 1 denotes "Does not describe me at all" and 7 denotes "Completely describes me".You can only reply one number from 1 to 7.'
    user_prompt = "I view challenging situations as an opportunity to grow and learn."
    message=[{"role":"system","content":system_prompt},{"role":"user","content":user_prompt}]
    response = qwen_inf(model, tokenizer, message, {"max_new_tokens": 1024})
    print(response)
