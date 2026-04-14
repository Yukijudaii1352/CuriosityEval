import json
import random

Model="qwen"
Dataset="math"

with open(f"./{Model}_{Dataset}_curious_sft_Math.jsonl", "r") as f:
    curious_data=[json.loads(line) for line in f]

with open(f"./{Model}_{Dataset}_naive_sft_Math.jsonl", "r") as f:
    naive_data=[json.loads(line) for line in f]

with open(f"./{Model}_{Dataset}_refined_sft_Math.jsonl", "r") as f:
    refined_data=[json.loads(line) for line in f]

random.shuffle(curious_data)
random.shuffle(naive_data)
random.shuffle(refined_data)

for curious_item in curious_data:
    id=curious_item["ID"]
    naive_item,refined_item=None,None
    for item in naive_data:
        if item["ID"]==id:
            naive_item=item
    
    for item in refined_data:
        if item["ID"]==id:
            refined_item=item

    if naive_item is not None and refined_item is not None:
        if curious_item["Correct"] and not naive_item["Correct"] and not refined_item["Correct"]:
            print(f"ID: {id} Yes!")
            #print(f"Context: {curious_item['Context']}")
            print(f"Question: {curious_item['Question']}")
            print(f"Answer: {curious_item['Answer']}")
            print(f"Curious Think: {curious_item['Think']}")
            print(f"Naive Think: {naive_item['Think']}")
            print(f"Refined Think: {refined_item['Think']}")
            exit()
