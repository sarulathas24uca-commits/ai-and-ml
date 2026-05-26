import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import random

# Download required datasets
nltk.download('punkt')
nltk.download('wordnet')

# Initialize lemmatizer
lemmatizer = WordNetLemmatizer()

# Intent-response dictionary
intents = {
    "greeting": {
        "patterns": ["hello", "hi", "hey", "good morning"],
        "responses": [
            "Hello!",
            "Hi there!",
            "Hey!"
        ]
    },

    "about": {
        "patterns": ["your name", "who are you", "about you"],
        "responses": [
            "I am a simple NLP chatbot.",
            "I am an AI assistant created using Python."
        ]
    },

    "help": {
        "patterns": ["help", "support", "assist me"],
        "responses": [
            "I can answer simple questions.",
            "Tell me what you need help with."
        ]
    },

    "bye": {
        "patterns": ["bye", "goodbye", "see you"],
        "responses": [
            "Goodbye!",
            "See you later!"
        ]
    }
}

# Function to preprocess text
def preprocess(text):
    tokens = word_tokenize(text.lower())
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    return tokens

# Function to get chatbot response
def chatbot_response(user_input):
    user_tokens = preprocess(user_input)

    for intent in intents.values():
        for pattern in intent["patterns"]:
            pattern_tokens = preprocess(pattern)

            # Check matching words
            if any(word in user_tokens for word in pattern_tokens):
                return random.choice(intent["responses"])

    return "Sorry, I don't understand."

# Chat loop
print("Simple NLP Chatbot")
print("Type 'bye' to stop.\n")

while True:
    user_input = input("You: ")

    response = chatbot_response(user_input)

    print("Bot:", response)

    if "bye" in user_i