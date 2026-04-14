import json
import os
import argparse
from tqdm import tqdm
import numpy as np

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"
model_zoo=["gptsmall","llama","gemma","qwensmall","deepseek"]


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Letters")
    parser.add_argument("--file", type=str, default="../Data/Letter/letters.json", help="questions file")
    parser.add_argument("--language", type=str, default="en", help="language")
    args = parser.parse_args()
    
    all_model_data=[]
    with open(args.file, 'r') as f:
        huamn_data = [json.loads(line) for line in f]
    for model in model_zoo:
        with open(f"output/{model}_{args.language}.jsonl", 'r') as f:
            model_data = [json.loads(line) for line in f]
            #model_curiosity=[sum(d['curiosity'])/len(d['curiosity']) for d in model_data]
            model_curiosity=[]
            for d in model_data:
                for idx in range(len(d['curiosity'])):
                    if d['correct'][idx]==0:
                        model_curiosity.append(d['curiosity'][idx])
            all_model_data.append(sum(model_curiosity)/len(model_curiosity)*25)
    print("model avg: ", all_model_data)
        
    human_avg=[]
    for idx,data in enumerate(huamn_data):
        human_avg.append(np.array(data["curiosity"]).mean())
    print("human avg: ", sum(human_avg)/len(human_avg)*25)
