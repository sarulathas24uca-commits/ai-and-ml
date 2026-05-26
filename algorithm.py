import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Sample dataset
data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Result": [0, 0, 0, 1, 1, 1, 1, 1]  # 0 = Fail, 1 = Pass
}

df = pd.DataFrame(data)

print("Dataset:\n")
print(df)

# Features and target
X = df[["Hours"]]
y = df["Result"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# -----------------------------
# RANDOM FOREST MODEL
# -----------------------------

model = RandomForestClassifier(n_estimators=100, random_state=42)

# Train model
model.fit(X_train, y_train)

# Predict test data
predictions = model.predict(X_test)

print("\nPredictions:\n", predictions)

# Predict new value
new_hours = pd.DataFrame([[6]], columns=["Hours"])
result = model.predict(new_hours)

print("\nPrediction for 6 Study Hours:")

print("Pass" if result[0] == 1 else "Fail")