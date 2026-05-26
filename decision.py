import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# Dataset
data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Result": [0, 0, 0, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)

X = df[["Hours"]]
y = df["Result"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = DecisionTreeClassifier()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("\nPredictions:\n", predictions)

# ✅ FIXED PREDICTION (NO WARNING)
new_hours = pd.DataFrame([[6]], columns=["Hours"])
result = model.predict(new_hours)

print("\nPrediction for 6 Study Hours:")

print("Pass" if result[0] == 1 else "Fail")