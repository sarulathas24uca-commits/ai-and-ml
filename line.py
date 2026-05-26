import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Sample dataset
data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Marks": [35, 40, 50, 55, 65, 70, 80, 90]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Dataset:\n")
print(df)

# Features (Input)
X = df[["Hours"]]

# Target (Output)
y = df["Marks"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42
)

# -----------------------------
# LINEAR REGRESSION MODEL
# -----------------------------

model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predict values
predictions = model.predict(X_test)

print("\nTesting Hours:\n")
print(X_test)

print("\nPredicted Marks:\n")
print(predictions)

# Predict new value
new_hours = [[9]]
predicted_marks = model.predict(new_hours)

print("\nPredicted Marks for 9 Study Hours:")
print(predicted_marks[0])