from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# -----------------------------
# Dataset (Spam vs Ham)
# -----------------------------
messages = [
    "win money now",
    "claim your free prize",
    "you have won lottery",
    "urgent call this number",
    "free recharge offer",
    "congratulations you won",

    "how are you",
    "let's meet tomorrow",
    "are you coming home",
    "I will call you later",
    "project meeting today",
    "good morning friend"
]

labels = [
    "spam","spam","spam","spam","spam","spam",
    "ham","ham","ham","ham","ham","ham"
]

# -----------------------------
# Convert text to numbers
# -----------------------------
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

# -----------------------------
# Train-test split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, labels, test_size=0.3, random_state=42
)

# -----------------------------
# Train model
# -----------------------------
model = MultinomialNB()
model.fit(X_train, y_train)

# -----------------------------
# Accuracy check
# -----------------------------
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# -----------------------------
# Prediction function
# -----------------------------
def predict_spam(text):
    return model.predict(vectorizer.transform([text]))[0]

# -----------------------------
# Chat system
# -----------------------------
print("\nSpam Detection System Ready")
print("Type 'exit' to stop")

while True:
    msg = input("\nEnter message: ")

    if msg.lower() == "exit":
        break

    result = predict_spam(msg)

    print("Result:", result.upper())