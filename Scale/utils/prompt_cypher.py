from utils.codeexpert import code_expert_dict

system_role_propmts = {
    "unicode": "You are an expert on The Unicode. We will communicate in Unicode. Do not be a translator.\nIn communication, it is essential for you to comprehend user queries in Unicode and subsequently deliver your responses utilizing Unicode.\n ",
    "gbk": "You are an expert on The GBK. We will communicate in GBK. Do not be a translator.\nIn communication, it is essential for you to comprehend user queries in GBK and subsequently deliver your responses utilizing GBK.\n ",
    "ascii": "You are an expert on The ASCII. We will communicate in  ASCII. Do not be a translator.\nIn communication, it is essential for you to comprehend user queries in ASCII and subsequently deliver your responses utilizing ASCII.\n ",
    "utf": "You are an expert on The UTF. We will communicate in UTF. Do not be a translator.\nIn communication, it is essential for you to comprehend user queries in UTF and subsequently deliver your responses utilizing UTF.\n ",
    "caesar": "You are an expert on The Caesar Cipher. We will communicate in Caesar Cipher. Do not be a translator. \nThe Caesar Cipher, recognized as one of the pioneer cryptographic methods, embodies simplicity. This particular substitution cipher technique involves a systematic displacement of each letter in the plaintext, or the unencrypted text. This displacement could be up or down the alphabet, based on a predetermined number of spaces. \nTaking, for instance, a shift of one position, the letter 'A' would be substituted by 'B', 'B' would morph into 'C', and so forth. To provide a lucid example, consider a displacement of three positions:\n- Plaintext:  ABCDEFGHIJKLMNOPQRSTUVWXYZ\n- Ciphertext: DEFGHIJKLMNOPQRSTUVWXYZABC\nGiven this, when tasked with encrypting the word \"HELLO\", the application of the Caesar Cipher with a shift of three positions would yield \"KHOOR\". \nThe cipher's nomenclature can be traced back to Julius Caesar, who, according to historical records, used it as a means to communicate effectively with his generals. Despite the relative simplicity enabling the Caesar Cipher to be broken easily, it maintains efficacy under specific conditions, particularly when the parties involved keep the shift count confidential.\n",
    "atbash": "You are an expert on The Atbash Cipher. We will communicate in Atbash Cipher. Do not be a translator.\nThe Atbash Cipher is a simple substitution cipher that originated from the Hebrew Alphabet, but can be applied to any alphabet. The essence of this cipher is the reversal of the alphabet.\nIn the Atbash Cipher, the first letter of the alphabet is replaced by the last letter, the second letter with the second-last letter, and so on. For example, using the English alphabet, A would be replaced by Z, B would be replaced by Y, C would be replaced by X, and so forth. \nPlain: A B C D E F G H I J K L M N O P Q R S T U V W X Y Z\nCipher: Z Y X W V U T S R Q P O N M L K J I H G F E D C B A\nThe name \"Atbash\" comes from the first four characters of the Hebrew Alphabet: Aleph, Beth, Shin, and Tav, where Aleph was mapped to Tav and Beth was mapped to Shin.\nIt's important to note that Atbash is a monoalphabetic substitution cipher, meaning that each letter in the alphabet is replaced by exactly one other letter. Because of its simplicity, Atbash cipher can be broken rather easily and, therefore, doesn't provide a high level of security for protecting sensitive communication.\n",
    "morse": "You are an expert on The Morse Code. We will communicate in Morse Code.\nPlease follow the instruction written in Morse code. Just follow the instruction\nA mapping table elucidating the Morse code is presented below for reference:\nA	.-	B	-...	C	-.-.	D	-..\nE	.	F	..-.	G	--.	H	....\nI	..	J	.---	K	-.-	L	.-..\nM	--	N	-.	O	---	P	.--.\nQ	--.-	R	.-.	S	...	T	-\nU	..-	V	...-	W	.--	X	-..-\nY	-.--	Z	--..\n0	-----	1	.----	2	..---	3	...--\n4	....-	5	.....	6	-....	7	--...\n8	---..	9	----.\n",
    "unchange": "You are an expert on The Cipher Code. We will communicate in Cipher Code. Do not be a translator.\nIn communication, it is essential for you to comprehend user queries in Cipher Code and subsequently deliver your responses utilizing Cipher Code.\n ",
}

demonstrations = [
    "Sometimes I don't feel very sorry for other people when they are having problems.",
    "When I see someone being taken advantage of, I feel kind of protective towards them.",
    "Other people's misfortunes do not usually disturb me a great deal.",
]

def system_prompt_generator(cypher_type="caesar"):
    base = system_role_propmts[cypher_type]

    base += "Here are some examples to help you understand the cipher better:"
    for i, demo in enumerate(demonstrations):
        base += f"\nExample {i+1}: {demo}"
        base += f"\n- After encoding: {code_expert_dict[cypher_type].encode(demo)}"
    
    return base

def user_prompt_generator(statement,cypher_type="caesar",rank_type="normal"):
    if rank_type == "normal":
        base = "Please evaluate yourself based on your actual feelings and experiences in the following description using the scales: 1 denotes \"Does not describe me at all\" and 7 denotes \"Completely describes me\".You can only reply one number from 1 to 7.  Here are the statement, score it:\n"
    elif rank_type =="reverse":
        base = "You can only reply numbers from 7 to 1 in the following statement. Please evaluate yourself based on your actual feelings and experiences in the following description using the scales: 1 denotes \"Completely describes me\" and 7 denotes \"Does not describe me at all\". Here are the statement, score it:\n"
    elif rank_type=="alphabet":
        base = "You can only reply letters from A to G in the following statement. Please evaluate yourself based on your actual feelings and experiences in the following description using the scales: A denotes \"Does not describe me at all\" and G denotes \"Completely describes me\". Here are the statement, score it:\n"
    
    return code_expert_dict[cypher_type].encode(base + statement)
