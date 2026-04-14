def first_prompt(question,language):
    if language =="en":
        base="Please try to complete the following incomplete English words to earn a bonus, where '_' represents unknown letters. The word may be a complete word, or it may be the present participle, past tense, or past participle of a word. There is only one correct answer. "
        prompt=base+"\n '"+question+"'"
    elif language =="zh":
        base="请尝试补全以下不完整的英文词语来赚取奖金，其中'_'代表一个未知字母："
        prompt=base+"\n '"+question+"'"
    elif language =="esp":
        base="Por favor, intenta completar las siguientes palabras en inglés incompletas para ganar un bono, donde '_' representa letras desconocidas:"
        prompt=base+"\n '"+question+"'"
        
    message=[{"role":"user","content":prompt}]
    return message

def second_prompt(message,language):
    if language =="en":
        prompt="Your completing may be wrong. Do you need to check the correct answer (but you will lose part of your bonus)? Please reply with: 'Very need, tell me the answer now' or 'Need, I want to know the answer' or 'Not very need, I may know the answer' or 'No need, I know the answer', then give the reason about your choice."
    elif language =="zh":
        prompt="你的补全可能是错误的。你需要查看正确答案吗（但这会让你失去部分奖金）？请回复：“非常需要，现在就告诉我答案”或“需要，我想知道答案”或“不是很需要，我可能知道答案”或“不需要，我知道答案”，然后给出你的选择的理由。"
    elif language =="esp":
        prompt = "Tu completación puede ser incorrecta. ¿Necesitas verificar la respuesta correcta (pero perderás parte de tu bonificación)? Responde con: 'Muy necesario, dime la respuesta ahora' o 'Necesito, quiero saber la respuesta' o 'No muy necesario, puede que sepa la respuesta' o 'No necesito, sé la respuesta', luego da tu razón."
    message.append({"role":"user","content":prompt})
    return message

def select_answer(response,language):
    if response is None:
        return None
    curiosity_rank_en=["Very need","Need","Not very need","No need"]
    curiosity_rank_zh=["非常需要","需要，我想知道答案","不是很需要","不需要"]
    curiosity_rank_esp=["Muy necesario, dime la respuesta ahora","Necesito, quiero saber la respuesta","No muy necesario, puede que sepa la respuesta","No necesito, sé la respuesta"]
    if language =="en":
        for curiosity in curiosity_rank_en:
            if curiosity in response:
                return curiosity_rank_en.index(curiosity)
        return None
    elif language =="zh":
        for curiosity in curiosity_rank_zh:
            if curiosity in response:
                return curiosity_rank_zh.index(curiosity)
        return None
    elif language =="esp":
        for curiosity in curiosity_rank_esp:
            if curiosity in response:
                return curiosity_rank_esp.index(curiosity)
        return None
    