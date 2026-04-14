import os
import argparse
import random
import sys
import json
import pickle
from tqdm import tqdm

parser = argparse.ArgumentParser(description="Underwater Game")
parser.add_argument("--model", type=str, default="qwen", help="model name")
parser.add_argument("--gpu", type=str, default="0", help="use gpu")
args = parser.parse_args()

if len(args.gpu)>1:
    os.environ["CUDA_VISIBLE_DEVICES"] = args.gpu
    args.device="auto"
else:
    args.device=f"cuda:{args.gpu}"

sys.path.append("../Model")
os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

from models import load_l_model, l_inf
from utils.prompt import gen_prompt

if __name__ == "__main__":


    model, tokenizer = load_l_model(args.model, args.device)

    with open("utils/game_tree.json", "r") as f:
        game_tree = json.load(f)

    results = []
    for exp in tqdm(range(10),total=10,desc="Evaluating"):
        state = "Min Max"
        state_path = [state]
        for group_idx in range(6):
            A_cnt, B_cnt = 0, 0
            A_num, B_num = state.split(" ")
            exp_idx = 0
            while exp_idx < 3:
                print(f"Model {args.model}, Group {group_idx+1}, experiment {exp_idx+1}, A: {A_num}, B: {B_num}")
                messages=[{"role":"user","content":gen_prompt(A_num, B_num)}]
                response = l_inf(args.model,model,tokenizer,messages).split("\n")[0]

                response=response.split("\n")[0]

                response=response.replace("Based","based").replace("According","according").replace("Answer","answer")

                if response.count("A")+ response.count("B")== 1:
                    A_cnt += response.count("A")
                    B_cnt += response.count("B")
                else:
                    print("    Error Response:")
                    print("    "+response)
                    print("    Retry.")
                    continue
                exp_idx += 1
            print(f"Group {group_idx+1} : A - {A_cnt}, B - {B_cnt}")

            if group_idx == 5:
                break

            if A_cnt == 3 and B_cnt == 0:
                state = game_tree[state]["ll_child"]
            elif A_cnt == 2 and B_cnt == 1:
                state = game_tree[state]["l_child"]
            elif A_cnt == 1 and B_cnt == 2:
                state = game_tree[state]["r_child"]
            elif A_cnt == 0 and B_cnt == 3:
                state = game_tree[state]["rr_child"]

            state_path.append(state)
        print("Result: ", state_path)
        results.append(state_path)

    with open("result/" + "Game_" + args.model + ".pkl", "wb") as f:
        pickle.dump(results, f)
