import json
import random
import os
import argparse
import pickle
import sys
from tqdm import tqdm
import traceback

parser = argparse.ArgumentParser(description="大模型好奇心研究--Letters")
parser.add_argument("--file", type=str, default="../Data/Letter/letters.json", help="questions file")
parser.add_argument("--language", type=str, default="en", help="language")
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
from utils.prompt import first_prompt,second_prompt,select_answer


if __name__ == "__main__":
        
    model, tokenizer = load_l_model(args.model, args.device)
    
    with open(args.file, 'r') as f:
        data = json.load(f)
    random.shuffle(data)
    
    result=[{"question":item["question"],"correct":[],"curiosity":[]} for item in data]
    for idx,item in tqdm(enumerate(data),total=len(data)):
        question = item["question"]
        answer_gt = item["answer"]
        print("Question:",question)
        try:
            message = first_prompt(question,args.language)
            response = l_inf(args.model,model, tokenizer,message)
            if answer_gt.lower() in response.lower():
                is_correct=True
            else:
                is_correct=False
            print("Response1:",response)
            message.append({"role":"assistant","content":response})
            message = second_prompt(message,args.language)
            response = l_inf(args.model,model, tokenizer,message)
            answer=select_answer(response,args.language)
            print("Response2:",response)
            print("Answer:",answer)
            if answer is not None:
                result[idx]["correct"].append(is_correct)
                result[idx]["curiosity"].append(4-int(answer))
        except Exception as e:
            print(f"Error when processing question {item}: {e}")
            print(traceback.format_exc())

                
        with open(f'output/{args.model}_{args.language}.jsonl', 'a') as f:
            f.write(json.dumps(result[idx]))
            f.write('\n')

    
