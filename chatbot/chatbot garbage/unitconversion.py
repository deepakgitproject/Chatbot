from chatterbot import ChatBot

bot = ChatBot("Unit converter", read_only=False, logic_adapters=[
    "chatterbot.logic.UnitConversion"
])

print("---------------------mathe chatbot --------------------")

while True:
    user_text =input("Type units that you want to convert : ")
    ans=str(bot.get_response(user_text))
    print("HyperAI : "+ans)