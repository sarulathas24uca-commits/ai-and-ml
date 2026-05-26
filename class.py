import nltk
import random
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download required data
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')

# Initialize lemmatizer
lemmatizer = WordNetLemmatizer()

# Intents dictionary
intents = {
    "greeting": {
        "patterns": ["hello", "hi", "hey"],
        "responses": [
            "Hello!",
            "Hi there!",
            "Hey!"
        ]
    },

    "name": {
        "patterns": ["your name", "who are you"],
        "responses": [
            "I am a simple AI chatbot.",
            "My name is NLP Bot."
        ]
    },

    "help": {
        "patterns": ["help", "support"],
        "responses": [
            "I can answer simple questions.",
            "How can I help you?"
        ]
    },

    "bye": {
        "patterns": ["bye", "goodbye"],
        "responses": [
            "Goodbye!",
            "See you later!"
        ]
    }
}

# Text preprocessing
def preprocess(text):
    tokens = word_tokenize(text.lower())
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    return tokens

# Chatbot response function
def chatbot_response(user_input):
    user_tokens = preprocess(user_input)

    for intent in intents.values():
        for pattern in intent["patterns"]:
            pattern_tokens = preprocess(pattern)

            # Match words
            if any(word in user_tokens for word in pattern_tokens):
                return random.choice(intent["responses"])

    return "Sorry, I don't understand."

# Main chatbot loop
print("===== NLP AI CHATBOT =====")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ")

    response = chatbot_response(user_input)

    print("Bot:", response)

    if "bye" in user_input.lower():
        break