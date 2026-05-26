import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Sample dataset
data = {
    "Age": [20, 25, 30, 35, 40],
    "Marks": [50, 60, 70, 80, 90]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Original Dataset:\n")
print(df)

# -----------------------------
# NORMALIZATION
# -----------------------------

# Create scaler object
scaler = MinMaxScaler()

# Normalize data
df[["Age", "Marks"]] = scaler.fit_transform(df[["Age", "Marks"]])

print("\nNormalized Dataset:\n")
print(df)