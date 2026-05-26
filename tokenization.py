import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

# Download tokenizer data
nltk.download('punkt')

# Initialize stemmer
stemmer = PorterStemmer()

# Chatbot responses
responses = {
    "hello": "Hi there!",
    "hi": "Hello!",
    "how": "I am doing great!",
    "name": "I am a simple NLP chatbot.",
    "bye": "Goodbye! Have a nice day.",
    "help": "I can answer simple questions."
}

print("Simple NLP Chatbot")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    # Tokenize sentence
    words = word_tokenize(user_input)

    # Stem words
    stemmed_words = [stemmer.stem(word) for word in words]

    response_found = False

    # Match keywords
    for word in stemmed_words:
        for key in responses:
            if stemmer.stem(key) == word:
                print("Bot:", responses[key])
                response_found = True
                break

        if response_found:
            break

    # Default response
    if not response_found:
        print("Bot: Sorry, I don't understand.")

    # Exit condition
    if "bye" in stemmed_words:
        break