import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler

# Sample dataset
data = {
    "Name": ["Arun", "Priya", "Kavin", "Meena", None],
    "Age": [21, 22, None, 20, 23],
    "Gender": ["Male", "Female", "Male", "Female", "Male"],
    "Marks": [85, 90, 78, None, 88]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Original Dataset:\n")
print(df)

# -----------------------------
# DATA PREPROCESSING
# -----------------------------

# 1. Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Name"] = df["Name"].fillna("Unknown")

# 2. Convert categorical data to numbers
encoder = LabelEncoder()
df["Gender"] = encoder.fit_transform(df["Gender"])

# 3. Feature Scaling
scaler = StandardScaler()
df[["Age", "Marks"]] = scaler.fit_transform(df[["Age", "Marks"]])

print("\nProcessed Dataset:\n")
print(df)