import numpy as np

# 3 samples, 2 features (e.g., Age, Income)
features = np.array([[25, 50000],
                     [35, 75000],
                     [45, 110000]])

# Mean values for each feature (1D array)
feature_means = np.array([35, 78333])

# Broadcasting subtracts feature_means from every row automatically
centered_features = features - feature_means
print("Centered Features:\n", centered_features)
