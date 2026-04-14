# Why Did Apple Fall To The Ground: Evaluating Curiosity In Large Language Model

This repository contains the implementation for the paper "Why Did Apple Fall To The Ground: Evaluating Curiosity In Large Language Model". 

## Project Structure

```
.
├── Models/          # Model implementations and registry
│   ├── models.py    # Model registry
│   └── LLM/         # Large Language Model implementations
│       └── qwen.py  # Example model implementation
├── Scale/           # Scaling experiments
├── CDIS/            # Curiosity-Driven Information Seeking experiments
├── CDTS/            # Curiosity-Driven Thrill Seeking experiments
├── Train/           # Training scripts for curiosity-driven learning
└── requirements.txt # Python dependencies
```

## Quick Start

### 1. Environment Installation

```bash
# Create conda environment
conda create -n my_curious python=3.10
conda activate my_curious

# Install dependencies
pip install -r requirements.txt
```

### 2. Model Registration

To register a new model, add its implementation in `./Models/models.py`. Follow the template provided in `./Models/LLM/qwen.py`:

```python
# Example registration in ./Models/models.py
from .LLM.qwen import qwen_load, qwen_inf

MODEL_REGISTRY = {
    "qwen": {
        "name_or_path": "/path/to/qwen/model",
        "load": qwen_load,
        "inf": qwen_inf
    },
    # Register your model here following the same structure
    "your_model": {
        "name_or_path": "/path/to/your/model",
        "load": your_load_function,
        "inf": your_inference_function
    }
}
```

## Running Experiments

### Scale Experiments
```bash
cd ./Scale
python run.py --model $MODEL_NAME
python analysis.py
```

### CDIS Experiments 
```bash
cd ./CDIS
python run.py --model $MODEL_NAME
python analysis.py
```

### CDTS Experiments 
```bash
cd ./CDTS
python run.py --model $MODEL_NAME
python analysis.py
```

Replace `$MODEL_NAME` with the registered model name (e.g., `qwen`, `your_model`).

## Training of Curiosity-Driven Learning

### Two-Stage Training Process

#### 1. Supervised Fine-Tuning (SFT)
```bash
cd ./Train
sh sft.sh
```

#### 2. Group Policy Optimization (GRPO)
```bash
cd ./Train
sh grpo.sh
```

The training process follows a two-stage approach: SFT for initial alignment followed by GRPO for curiosity-driven reinforcement learning.

## Configuration

Key parameters can be modified in the respective experiment directories:
- Model parameters in `./Models/models.py`
- Experiment settings in each `run.py` file
- Training hyperparameters in `./Train/sft.sh` and `./Train/grpo.sh`

## Results Analysis

After running experiments, use the analysis scripts in each directory to generate results and visualizations:

```bash
cd ./CDQ
python run.py --model $MODEL_NAME --data $DETECT_OR_MATH
```
