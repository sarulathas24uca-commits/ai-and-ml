import nltk
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

nltk.download('punkt')

# -----------------------------
# Sample Dataset (Training Data)
# -----------------------------
texts = [
    "I love this movie",
    "This is amazing",
    "I am very happy",
    "What a great experience",
    "I enjoy this a lot",

    "I hate this",
    "This is bad",
    "Very boring movie",
    "I am sad",
    "Worst experience ever"
]

labels = [
    "positive",
    "positive",
    "positive",
    "positive",
    "positive",

    "negative",
    "negative",
    "negative",
    "negative",
    "negative"
]

# -----------------------------
# Convert text to numeric form
# -----------------------------
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

# -----------------------------
# Split dataset
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, labels, test_size=0.2, random_state=42
)

# -----------------------------
# Train Model
# -----------------------------
model = MultinomialNB()
model.fit(X_train, y_train)

# -----------------------------
# Test Accuracy
# -----------------------------
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# -----------------------------
# Predict Custom Input
# -----------------------------
def predict_sentiment(text):
    data = vectorizer.transform([text])
    return model.predict(data)[0]

# -----------------------------
# User Input
# -----------------------------
while True:
    user_input = input("\nEnter text (or type 'exit'): ")

    if user_input.lower() == "exit":
        break

    result = predict_sentiment(user_input)
    print("Sentiment:", result)