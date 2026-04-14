model="mistral"
gpu="3"
nohup python -u run.py --model $model --gpu $gpu > log/$model.log 2>&1 &