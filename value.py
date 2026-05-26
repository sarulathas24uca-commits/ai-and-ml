import pandas as pd

# Sample dataset with missing values
data = {
    "Name": ["Arun", "Priya", None, "Meena", "Rahul"],
    "Age": [21, None, 22, 20, None],
    "Marks": [85, 90, None, 75, 88]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Original Dataset:\n")
print(df)

# -----------------------------
# Handle Missing Values
# -----------------------------

# Fill missing names
df["Name"] = df["Name"].fillna("Unknown")

# Fill missing Age with average age
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Fill missing Marks with average marks
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nDataset After Handling Missing Values:\n")
print(df)