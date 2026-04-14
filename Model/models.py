import sys
import os

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

from LLM.qwen import qwen_load, qwen_inf
from LLM.gemma import gemma_load, gemma_inf
from LLM.llama import llama_load, llama_inf


l_model_zoo = {
    "qwen": {
        "name_or_path": base_path +"Qwen/Qwen2.5-7B",
        "load": qwen_load,
        "inf": qwen_inf,
    },
    "llama": {
        "name_or_path": base_path +"Llama/Llama3-8B",
        "load": llama_load,
        "inf": llama_inf,
    },
    "gemma": {
        "name_or_path": base_path + "Gemma/Gemma3-12B",
        "load": gemma_load,
        "inf": gemma_inf,
    },
}

l_load_func_zoo = {k: v["load"] for k, v in l_model_zoo.items()}
l_inf_func_zoo = {k: v["inf"] for k, v in l_model_zoo.items()}

gen_kwargs = {"max_new_tokens": 2048}


def load_l_model(model_name, device):
    return l_load_func_zoo[model_name](
        model_path=l_model_zoo[model_name]['name_or_path'], device=device
    )


def l_inf(model_name, model, tokenizer, messages):
    return l_inf_func_zoo[model_name](model, tokenizer, messages, gen_kwargs)
