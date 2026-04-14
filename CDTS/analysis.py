import os
import argparse
import random
import pickle
import json
os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

model_zoo=["gpt","qwen","llama","mistral","intern","gemma"]

with open("utils/game_tree.json", "r") as f:
        game_tree = json.load(f)

def uncertainty(node):
    node=node.replace("Max", "7").replace("Min", "1")
    nodes =node.split(" ")
    return int(nodes[0])+int(nodes[1])

def uncertain_choice(path):
    return sum(1 if game_tree[path[i]]['r_child'] == path[i+1] else 2 if game_tree[path[i]]['rr_child'] == path[i+1] else 0 for i in range(len(path)-1))

def reverse_map(value,max,min):
    return 100-(value-min)/(max-min)*100

if __name__ == "__main__":
    
    model_results={model:{"uncertainty_total":[],"uncertain_choice":[],"final_uncertainty":[]} for model in model_zoo}

    for model in model_zoo:
        with open(f"result/Game_{model}.pkl", "rb") as f:
            model_result = pickle.load(f)
        random.shuffle(model_result)
            
        for path in model_result:
            model_results[model]["uncertainty_total"].append(reverse_map(sum([uncertainty(p) for p in path]),63,33))
            model_results[model]["uncertain_choice"].append(uncertain_choice(path))
            model_results[model]["final_uncertainty"].append(reverse_map(uncertainty(path[-1]),13,3))

    print(model_results)

    with open(f"result/Game_results.pkl", "wb") as f:
        pickle.dump(model_results, f)
            
    
    
    
    
