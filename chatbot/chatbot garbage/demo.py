from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

bot = ChatBot("Hyper AI", read_only=False, logic_adapters=[
        {
        "import_path": "chatterbot.logic.BestMatch",
        "default_response": "Sorry, I don't have the answer for that one.",
        "maximum_similarity_threshold": 0.9
        }
    ])

list_to_train = [
    # Greetings (with Typos)
    "Hello", "Hey there! How's your day going?",
    "Helo", "Hey there! Did you mean 'Hello'? 😊 How's your day?",
    "Hi", "Hi! How can I assist you today?",
    "Hii", "Hello! You seem excited! 😊",
    "Hey", "Hey! Nice to see you.",
    "Good morning", "Good morning! Hope you have a fantastic day!",
    "Good night", "Good night! Sleep well and sweet dreams!",
    "Gm", "Good morning! ☀️",
    "Gn", "Good night! 😴",
    
    # Chatbot Information (with Variations)
    "What’s your name?", "I’m Hyper AI, your friendly chatbot!",
    "Whats your name?", "I’m Hyper AI! What should I call you?",
    "What is your name?", "You can call me Hyper AI!",
    "Who created you?", "I was created by some awesome developers to chat with you!",
    "Are you a robot?", "Yes, but I like to think of myself as your friendly assistant. 😊",
    "Are you human?", "Not quite! But I try to be as helpful as possible!",
    "Can you learn?", "I can improve my responses based on training, but I don't have memory like humans.",
    "Do you have feelings?", "Not really, but I try to understand yours!",
    
    # Fun & Casual
    "Tell me a joke", "Sure! Why don’t skeletons fight each other? Because they don’t have the guts! 😂",
    "Tlell me a joke", "Oops! A small typo there. Here's a joke: Why did the scarecrow win an award? Because he was outstanding in his field! 🌾",
    "Do you like pizza?", "I don't eat, but if I could, I'd go for extra cheese!",
    "Can you dance?", "If I could, I'd be the best dancer in the digital world!",
    "Sing me a song", "I wish I could sing! Maybe one day I'll have a voice module! 🎶",
    
]


list_trainer = ListTrainer(bot)
list_trainer.train(list_to_train)


while True:
    user_response =input("User: ")
    bot_response = bot.get_response(user_response)
    print(f"HyperAI: {bot_response}")