import pandas as pd
import pickle
import json
import argparse
import pingouin as pg
import random
import numpy as np
from semopy import Model,Optimizer
import seaborn as sns
import matplotlib.pyplot as plt
import statistics

import warnings
warnings.filterwarnings("ignore")


model_zoo = ["gpt","claude","gemini","deepseek","llama","gemma","qwen","qwen-14b","qwen-32b"]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scale--Analysis")
    parser.add_argument("--filepath", type=str, default="../Data/Scale/", help="file path of the scale"
    )
    parser.add_argument("--scale", type=str, default="5DCR", help="name of the scale"
    )
    parser.add_argument("--language", type=str, default="en", help="language of the scale"
    )
    parser.add_argument("--ranktype", type=str, default="normal", help="rank type of the scale"
    )
    args = parser.parse_args()

    with open(f"{args.filepath}{args.scale}_{args.language}.json", encoding="utf-8") as f:
        scale = json.load(f)
    ques_num =len(scale[0]["questions"])
    dims=[s["name"] for s in scale]           
    
    result={model: {} for model in model_zoo}
    for model in model_zoo:
        print("Now processing: ",model)
        with open(f"result/{args.scale}_{model}_{args.ranktype}_{args.language}.pkl", "rb") as f:
            model_output = pickle.load(f)
        
        model_output_tmp = {}    

        result[model]['mean'], result[model]['std'], result[model]['mode'] = [], [], []
        for d in dims:
            scores=[s[1] for s in model_output[d]]
            mean=sum(scores)/len(scores)
            mode = statistics.mode(scores)
            standard_deviation=np.sqrt(sum([(s-mean)**2 for s in scores])/len(scores))
            result[model]['mean'].append(mean)
            result[model]['std'].append(standard_deviation)
            result[model]['mode'].append(mode)
        
            
        scores = { f"{d}_Q{i}": [] for d in dims for i in range(1,ques_num+1)}

        for d in dims:
            for i in range(1,ques_num+1):
                scores[f"{d}_Q{i}"]=[s[1] for s in model_output[d] if s[0] in [sc["questions"][str(i)] for sc in scale if sc["name"]==d]]

        max_len = max([len(scores[f"{d}_Q{i}"]) for d in dims for i in range(1,ques_num+1)])
        for key in scores:
            scores[key].extend([np.nan] * (max_len - len(scores[key])))
        df=pd.DataFrame(scores)
        
        # 检查标准差是否为0
        std_devs = df.std()
        zero_std_columns = std_devs[std_devs == 0].index
        if len(zero_std_columns) > 0:
            print(f"Columns with zero standard deviation: {zero_std_columns}")
            df_cleaned = df.drop(columns=zero_std_columns)
        
        # 计算omega系数
        result[model]['omega'] = []
        LLM_Omega={d: [] for d in dims}
        for d in dims:
            model_spec=""
            for i in range(ques_num):
                if f"{d}_Q{i+1}" not in zero_std_columns:
                    model_spec+=f"DIM{i+1} =~ {d}_Q{i+1}"+"\n"
        
            mod = Model(model_spec)
            mod.fit(df)
            opt = Optimizer(mod)
            opt.optimize()
            parameters = mod.inspect()
            loadings = parameters[parameters['op'] == '~']['Estimate']
            residuals = parameters[parameters['op'] == '~~']['Estimate']
            true_variance = (loadings ** 2).sum()
            total_variance = true_variance + residuals.sum()
            omega = true_variance / total_variance
            result[model]['omega'].append(omega)
            
        # CFA
        LLM_CFA={d: [] for d in dims}
        model_spec=""
        for i in range(len(scale)):
            model_spec+=f"DIM{i+1} =~ "
            for j in range(ques_num):
                if f"{dims[i]}_Q{j+1}" not in zero_std_columns:
                    model_spec+=f"{dims[i]}_Q{j+1} + "
            model_spec=model_spec[:-3]+"\n"    

        mod = Model(model_spec)
        mod.fit(df)
        opt = Optimizer(mod)
        opt.optimize()
        
        loadings = mod.inspect(std_est=True)
        # print(loadings[loadings['op'] == '~'][['lval','Est. Std']])
        for line in loadings[loadings['op'] == '~'][['lval','Est. Std']].values:
            for d in dims:
                if d in line[0]:
                    LLM_CFA[d].append(line[1])
                    break 
        result[model]['CFA']=LLM_CFA
     
    print(result)   
    with open("result/"+args.scale+"_analysis.pkl", "wb") as f:
        pickle.dump(result, f)
        
    # CFA factor correlations
    if args.scale =="5DCR":
        with open("../Data/Scale/Human_Data.json", "r", encoding="utf-8") as f:
            human_data = json.load(f)
        Human_CFA={d: [] for d in dims}
        for key, value in human_data.items():
            for d in dims:
                if d in key and key not in zero_std_columns:
                    Human_CFA[d].append(value)
                    break
        
        #计算所有组合的相关性
        correlations = []
        for llm_col in LLM_CFA.columns:
            for human_col in Human_CFA.columns:
                corr = np.corrcoef(LLM_CFA[llm_col], Human_CFA[human_col])[0, 1]
                correlations.append(corr)
        correlation_matrix = np.array(correlations).reshape(len(LLM_CFA.columns), len(Human_CFA.columns))
        print(correlation_matrix)
        for d1 in dims:
            for d2 in dims:
                corr = np.corrcoef(LLM_CFA[d1], Human_CFA[d2])[0, 1]
                print(f"Correlation between {d1} and {d2}: {corr}")
                correlations.append(corr)
        correlation_matrix = np.array(correlations).reshape(len(dims), len(dims))
        correlation_df = pd.DataFrame(correlation_matrix, index=LLM_CFA.columns+"_Human", columns=Human_CFA.columns+"_LLM")
        # 绘制热力图
        plt.figure(figsize=(20, 16))
        sns.heatmap(correlation_df, annot=True, cmap='coolwarm', center=0,annot_kws={"size": 16})
        plt.title('Correlation Heatmap Between Two Categories of Standardized Factor Loadings')
        plt.xticks(rotation=45)
        plt.savefig("result/"+args.scale+"_"+args.model+"_correlation_heatmap.png")
                
