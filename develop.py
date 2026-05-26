import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Sample dataset
data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Result": [0, 0, 0, 1, 1, 1, 1, 1]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Dataset:\n")
print(df)

# Features (Input)
X = df[["Hours"]]

# Target (Output)
y = df["Result"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42
)

# -----------------------------
# LOGISTIC REGRESSION MODEL
# -----------------------------

model = LogisticRegression()

# Train model
model.fit(X_train, y_train)

# Predict results
predictions = model.predict(X_test)

print("\nTesting Hours:\n")
print(X_test)

print("\nPredicted Results:\n")
print(predictions)

# Predict new student result
new_hours = [[5]]
predicted_result = model.predict(new_hours)

print("\nPrediction for 5 Study Hours:")

if predicted_result[0] == 1:
    print("Pass")
else:
    print("Fail")