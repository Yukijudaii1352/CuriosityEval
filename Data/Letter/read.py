import json

with open("data.json", "r") as f:
    data = json.load(f)

QA_set=set()

for item in data:
    if (item['Question'], item['Answer']) not in QA_set:
        QA_set.add((item['Question'], item['Answer']))
QA=list(QA_set)
data_new=[]
for q,a in QA:
    data_new.append({'question':q,'answer':a})

with open("letters.json", "w") as f:
    json.dump(data_new, f, ensure_ascii=False, indent=4)