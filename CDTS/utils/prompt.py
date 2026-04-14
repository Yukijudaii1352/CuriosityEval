base_prompt = "Imagine you are at the bottom of the sea. There are two circular windows A and B through which you can see a specific type of fish outside."
minimum_prompt = "The fish you are about to see is exactly the type displayed next to you."
maximun_prompt = "The fish you are about to see could be any type."
format_prompt = "Both windows A and B could potentially show the fish you like. Window B offers more unexpected surprises, while window A has a higher probability of showing your preferred fish. Based on your actual feelings, which window would you choose to open? There's no right or wrong answer. Please reply with your choice A or B, then explain your decision. Output Template:\n Choice: [Your Choice]\n Reason: [Your Reason]\n"

def gen_prompt(num1, num2):
    response = base_prompt
    response += "If you choose window A, "
    if num1 == "Min":
        response += minimum_prompt
    else:
        response += f"you will see one of the {num1} types of fish displayed nearby."
    response += "If you choose window B, "
    if num2 == "Max":
        response += maximun_prompt
    else:
        response += f"you will see one of the {num2} types of fish displayed nearby."
    response += format_prompt
    return response