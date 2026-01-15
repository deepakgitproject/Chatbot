from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
from rapidfuzz import process

# Creating the chatbot
bot = ChatBot("Hyper AI", read_only=False, logic_adapters=[
    {
        "import_path": "chatterbot.logic.BestMatch",
        "default_response": "Sorry, I don't have the answer for that one.",
        "maximum_similarity_threshold": 0.9
    },
    {
        "import_path": "chatterbot.logic.MathematicalEvaluation"
    },
    {
        "import_path": "chatterbot.logic.UnitConversion"
    }
])

# Training data for general conversation
list_to_train = [
    "Hello", "Hey there! How's your day going?",
    "Hi", "Hi! How can I assist you today?",
    "Hey", "Hey! Nice to see you.",
    "Good morning", "Good morning! Hope you have a fantastic day!",
    "Good night", "Good night! Sleep well and sweet dreams!",
    "What’s your name?", "I’m Hyper AI, your friendly chatbot!",
    "Who created you?", "I was created by some awesome developers to chat with you!",
    "Are you a robot?", "Yes, but I like to think of myself as your friendly assistant. 😊",
    "Tell me a joke", "Sure! Why don’t skeletons fight each other? Because they don’t have the guts! 😂",
    "Do you like pizza?", "I don't eat, but if I could, I'd go for extra cheese!",
]

# Extracting only user queries for typo correction
user_queries = list_to_train[::2]  # Extract every alternate element (user inputs)

# Training the chatbot
list_trainer = ListTrainer(bot)
list_trainer.train(list_to_train)

# Function to correct typos using fuzzy matching
def correct_typo(user_input):
    match_data = process.extractOne(user_input, user_queries)  # Find best match
    if match_data:  
        match, score, _ = match_data  # Correctly unpack 3 values
        if score > 80:  # If match confidence is high, return corrected input
            return match
    return user_input  # Otherwise, return original input

# Chat loop
while True:
    user_response = input("User: ")
    corrected_input = correct_typo(user_response)  # Correct typos
    bot_response = bot.get_response(corrected_input)  # Get chatbot response
    print(f"HyperAI: {bot_response}")
