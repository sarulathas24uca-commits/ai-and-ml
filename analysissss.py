# Simple AI Chatbot in Python

print("AI Bot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("AI Bot: Goodbye!")
        break

    elif "hello" in user or "hi" in user:
        print("AI Bot: Hi there!")

    elif "how are you" in user:
        print("AI Bot: I'm fine and ready to help!")

    elif "your name" in user:
        print("AI Bot: I am a simple Python AI bot.")

    elif "weather" in user:
        print("AI Bot: I cannot check live weather yet.")

    else:
        print("AI Bot: Sorry, I don't understand.")