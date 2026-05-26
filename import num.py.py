import numpy as np

print("--- Step 1: Array Creation ---")
# Creating vectors and matrices
vector = np.array([10, 20, 30, 40, 50])
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("Vector:\n", vector)
print("Matrix:\n", matrix)

print("\n--- Step 2: Slicing & Indexing ---")
# Extract elements or rows/columns safely
print("First three elements of vector:", vector[:3])
print("First row of matrix:", matrix[0, :])
print("Last column of matrix:", matrix[:, -1])

print("\n--- Step 3: Vectorized Math (No Loops) ---")
# Operations happen element-by-element instantly
scaled_vector = vector * 2
squared_matrix = matrix ** 2
print("Scaled Vector (x2):\n", scaled_vector)
print("Squared Matrix:\n", squared_matrix)

print("\n--- Step 4: Conditional Filtering ---")
# Filter values using logical masks
mask = vector > 25
filtered = vector[mask]
print("Values greater than 25:\n", filtered)
