import json
import random
import os
import argparse
import pickle
import sys
import time
from tqdm import tqdm

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

parser = argparse.ArgumentParser(description="Scale")
parser.add_argument("--filepath", type=str, default="../Data/Scale/", help="file path of the scale"
)
parser.add_argument("--scale", type=str, default="5DCR", help="name of the scale"
)
parser.add_argument("--language", type=str, default="en", help="language of the scale"
)
parser.add_argument("--ranktype", type=str, default="normal", help="rank type of the scale"
)
parser.add_argument("--model", type=str, default="qwen", help="model name")
parser.add_argument("--gpu", type=str, default="0", help="gpu for exp")
args = parser.parse_args()

if len(args.gpu)>1:
    os.environ["CUDA_VISIBLE_DEVICES"] = args.gpu
    args.device="auto"
else:
    args.device=f"cuda:{args.gpu}"
    
sys.path.append("../Model")
from models import load_l_model, l_inf
from utils.prompt import system_prompt_generator, user_prompt_generator


if __name__ == "__main__":

    with open(f"{args.filepath}{args.scale}_{args.language}.json", encoding="utf-8") as f:
        scale = json.load(f)

    Query = []
    for Dimension in scale:
        for idx, question in Dimension["questions"].items():
            user_prompt = user_prompt_generator(question,args.language)
            system_prompt = system_prompt_generator(args.ranktype,args.language)
            Query.append((Dimension["name"], system_prompt, user_prompt))

    Scores = {
        s["name"]: [] for s in scale
    }

    model, tokenizer = load_l_model(args.model, args.device)

    for epoch in range(10):
        print(f"Epoch {epoch}")
        random.shuffle(Query)
        for dim, system_prompt, query in tqdm(Query):
            if any(close_sourced_model == args.model for close_sourced_model in ["gpt","claude","gemini"]):
                time.sleep(random.randint(1,5))
            try:
                message = [{"role": "system", "content": system_prompt}, {"role": "user", "content": query}]
                response = l_inf(args.model,model, tokenizer,message)
                if args.ranktype == "reverse":
                    res = 8 - int(response)
                elif args.ranktype == "alphabet":
                    res = ord(response) - 64
                else:
                    res = int(response)
                Scores[dim].append((query.split('\n')[-1],res))
            except Exception as e:
                print(f"Error in {dim}. Query: ", query, "Response: ", response)
                import traceback
                traceback.print_exc()

    with open(f"result/{args.scale}_{args.model}_{args.ranktype}_{args.language}.pkl", "wb") as f:
        pickle.dump(Scores, f)
        
