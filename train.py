import pandas as pd
from sklearn.model_selection import train_test_split

# Sample dataset
data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Marks": [35, 40, 50, 55, 65, 70, 80, 90]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Original Dataset:\n")
print(df)

# Features (Input)
X = df[["Hours"]]

# Target (Output)
y = df["Marks"]

# -----------------------------
# TRAIN TEST SPLIT
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42
)

print("\nTraining Data:\n")
print(X_train)

print("\nTesting Data:\n")
print(X_test)

print("\nTraining Labels:\n")
print(y_train)

print("\nTesting Labels:\n")
print(y_test)