from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

# Sample dataset (you can expand this)
data = [
    ("Win money now", "spam"),
    ("Lowest price offer click here", "spam"),
    ("Congratulations you won a lottery", "spam"),
    ("Call me when you are free", "ham"),
    ("Let's meet for lunch tomorrow", "ham"),
    ("Are you coming to office today", "ham"),
    ("Exclusive deal just for you", "spam"),
    ("Please review the report", "ham"),
]

# Split data
texts = [x[0] for x in data]
labels = [x[1] for x in data]

X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=0.3, random_state=42
)

# Create pipeline: text → vector → model
model = Pipeline([
    ("vectorizer", CountVectorizer()),
    ("classifier", MultinomialNB())
])

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))

# Try your own message
while True:
    msg = input("\nEnter message (or 'exit'): ")
    if msg.lower() == "exit":
        break
    result = model.predict([msg])[0]
    print("Prediction:", result)