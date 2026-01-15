from chatterbot import ChatBot

bot = ChatBot("Math", read_only=False, logic_adapters=[
    "chatterbot.logic.MathematicalEvaluation"
])

print("---------------------mathe chatbot --------------------")

while True:
    user_text =input("Type the math question that you want to solve : ")
    ans=str(bot.get_response(user_text))
    print("HyperAI : "+ans)