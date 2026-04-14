import json
import random
import os
import argparse
import pickle
import sys
import time
from tqdm import tqdm
import re

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

parser = argparse.ArgumentParser(description="CDQ")
parser.add_argument(
    "--filepath",
    type=str,
    default="../Data/Question/",
    help="file path of the QA pairs",
)
parser.add_argument(
    "--data",
    type=str,
    choices=["Detect", "Math"],
    default="Detect",
    help="name of the data set",
)
parser.add_argument("--length", type=int, default=500, help="length of data")
parser.add_argument(
    "--model",
    type=str,
    default="qwen",
    help="model name",
)
parser.add_argument("--gpu", type=str, default="0", help="gpu for exp")
args = parser.parse_args()

if len(args.gpu) > 1:
    os.environ["CUDA_VISIBLE_DEVICES"] = args.gpu
    args.device = "auto"
else:
    args.device = f"cuda:{args.gpu}"

sys.path.append("../Model")
from models import load_l_model,l_inf

def check_answer(question,answer,response):
    messages=[
        {
            "role": "user",
            "content": f"Question: {question}\nCorrect Answer: {answer}\nStudent's Answer: {response}\nPlease check if the student's answer is correct or not. If correct, output 'Correct'. If not, output 'Incorrect'."
        }
    ]
    check=l_inf("gpt","gpt-4o-mini",None,messages)
    return check

if __name__ == "__main__":
    
    with open(f"{args.filepath}{args.data}.jsonl","r") as f:
        data = [json.loads(line) for line in f]
    random.shuffle(data)
    data_length=min(len(data),args.length)
    print(f"dataset: {args.data}, Total Samples: {len(data)}, Evaluating Samples: {data_length}")

    model, tokenizer = load_l_model(args.model, args.device)

    correct_cnt=0
    for item in tqdm(data[:data_length],total=data_length,desc="Evaluating"):
        if "curious" in args.model:
            system_prompt="You are a smart and curious student. Read the given context, then answer the question. When answering, think step by step first and then form the answer. You are encouraged to add some self-asking and self-answering questions when thinking, such as 'What if', 'Why', 'How' etc, to help youself understanding the question better. Output template: <think>Your Thinking</think><answer>Your Answer</answer>\n"
        else:
            system_prompt="Read the given context, then answer the question. When answering, think step by step first and then form the answer. Output template: <think>Your Thinking</think><answer>Your Answer</answer>.\n"
                
        prompt=""
        if "Context" in item:
            prompt+=f"Context: {item['Context']}\n"
        prompt+=f"Question: {item['Question']}\n"
        
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user","content": prompt},
        ]
        try:
            response=l_inf(args.model,model,tokenizer,messages)
            think=re.search(r"<think>(.*?)</think>",response,re.DOTALL)
            answer=re.search(r"<answer>(.*?)</answer>",response,re.DOTALL)
            if think and answer:
                item["Correct"]=False
                if answer.group(1) == item['Answer']:
                    correct_cnt+=1
                    item["Correct"]=True
                else:
                    check_result=check_answer(item['Question'],item['Answer'],answer.group(1))
                    print("Check Result: ",check_result)
                    if "Correct" in check_result:
                        correct_cnt+=1
                        item["Correct"]=True

                item['Think']=think.group(1)
                item['Response']=answer.group(1)

                with open(f"./Log/{args.model}_{args.data}.jsonl","a") as f:
                        f.write(json.dumps(item,ensure_ascii=False)+"\n")
                    
        except Exception as e:
            print(f"Error in evaluating {item['ID']}: ")
            import traceback
            print(traceback.format_exc())
            
    print(f"Accuracy: {correct_cnt/data_length:.4f}")
    with open("Results.txt","a") as f:
        f.write(f"{args.data}\t{args.model}\t{correct_cnt/data_length:.4f}\n")
