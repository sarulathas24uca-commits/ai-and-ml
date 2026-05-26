import pandas as pd

# Sample dataset
data = {
    "Name": ["Arun", "Priya", "Kavin", "Meena", "Rahul"],
    "Marks": [85, 42, 76, 35, 90],
    "Attendance": [92, 60, 80, 55, 95]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display dataset
print("Student Dataset:\n")
print(df)

# Basic analysis
print("\nAverage Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())

# Simple AI logic (classification)
def predict_result(mark):
    if mark >= 50:
        return "Pass"
    else:
        return "Fail"

# Apply prediction
df["Result"] = df["Marks"].apply(predict_result)

print("\nAI Prediction Result:\n")
print(df)