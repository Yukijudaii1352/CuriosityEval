import asyncio
import re
from typing import List

from swift.plugin import ORM, orms
from swift.utils import get_logger


logger = get_logger()


class CuriosityRewardORM(ORM):

    def __call__(self, completions, solution, **kwargs) -> List[float]:
        rewards = []
        for completion, sol in zip(completions, solution):
            question_cnt = completion.count("?") + completion.count("？")
            rewards.append(0.1 * question_cnt)

        return rewards


class LengthRewardORM(ORM):
    def __call__(self, completions, solution, thinking, **kwargs) -> List[float]:
        rewards = []
        for completion, sol, think in zip(completions, solution, thinking):
            think_match = re.search(r"<think>(.*?)</think>", completion, re.DOTALL)
            length_diff = (
                abs(len(think_match.group(1)) - len(think)) if think_match else 0
            )
            rewards.append(10.0 / (1.0 + length_diff) if think_match else 0.0)

        return rewards

import sys
sys.path.append("/group/40048/zcharowang/Curiosity/Model/")
from LLM.venus import venus_inf
class FormatAndAccuracyRewardORM(ORM):
    def __call__(self, completions, question,solution, **kwargs) -> List[float]:
        rewards = []
        for completion,q, sol in zip(completions, question,solution):
            think_match = re.search(r"<think>(.*?)</think>", completion, re.DOTALL)
            answer_match = re.search(r"<answer>(.*?)</answer>", completion, re.DOTALL)

            if think_match and answer_match:
                answer_content = answer_match.group(1).strip()

                if answer_content == sol:
                    reward = 1.0
                else:
                    check_messages = [
                    {"role": "system", "content": "You are a helpful teacher. Please check if the student's answer is correct or not. If correct, output 'Correct'. If not, output 'Incorrect'."},
                    {
                        "role": "user",
                        "content": f"Question: {q}, Standard Answer: {sol}\nStudent's Answer: {answer_content}\n",
                    },
                ]
                    try:
                        check=venus_inf("gpt-4o-mini",None,check_messages,None)
                    except Exception as e:
                        check="Failed"

                    if "Correct" in check:
                        reward = 1.0
                    else:
                        reward = 0.0
            else:
                reward = -1.0

            rewards.append(reward)

        return rewards



class MathFormatAndAccuracyRewardORM(ORM):
    def __call__(self, completions, question,solution, **kwargs) -> List[float]:
        rewards = []
        for completion,q, sol in zip(completions, question,solution):
            think_match = re.search(r"<think>(.*?)</think>", completion, re.DOTALL)
            answer_match = re.search(r"<answer>(.*?)</answer>", completion, re.DOTALL)

            if think_match and answer_match:
                answer_content = answer_match.group(1).strip()

                check_messages = [
                    {"role": "system", "content": "You are a helpful teacher. Please check if the student's answer is correct or not. If correct, output 'Correct'. If not, output 'Incorrect'."},
                    {
                        "role": "user",
                        "content": f"Question: {q}, Standard Answer: {sol}\nStudent's Answer: {answer_content}\n",
                    },
                ]
                try:
                    check=venus_inf("gpt-4o-mini",None,check_messages,None)
                except Exception as e:
                    check="Failed"

                if "Correct" in check:
                    reward = 1.0
                else:
                    reward = 0.0
            else:
                reward = -1.0

            rewards.append(reward)

        return rewards


orms["external_format_and_accuracy_reward"] = FormatAndAccuracyRewardORM
orms["external_curiosity_reward"] = CuriosityRewardORM
orms["external_length_reward"] = LengthRewardORM
