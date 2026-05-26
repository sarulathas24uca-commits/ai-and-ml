import pandas as pd

# Sample dataset
data = {
    "Name": ["Arun", "Priya", "Kavin", "Meena"],
    "Maths": [80, 90, 75, 85],
    "Science": [70, 95, 80, 75]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Original Dataset:\n")
print(df)

# -----------------------------
# FEATURE ENGINEERING
# -----------------------------

# Create Total Marks feature
df["Total"] = df["Maths"] + df["Science"]

# Create Average feature
df["Average"] = df["Total"] / 2

# Create Performance feature
df["Performance"] = df["Average"].apply(
    lambda x: "Good" if x >= 80 else "Average"
)

print("\nDataset After Feature Engineering:\n")
print(df)