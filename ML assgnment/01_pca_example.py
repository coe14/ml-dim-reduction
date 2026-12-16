import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# Journey 1: PCA (Principal Component Analysis) - Unsupervised
# Example: 6 students measured by [study_hours, practice_problems] (no class labels used)
X = np.array([
    [1.0, 12.0],
    [2.0, 21.0],
    [2.5, 24.0],
    [5.0, 52.0],
    [6.0, 61.0],
    [7.5, 74.0],
])

# Step 1: Standardize features so different scales are fair
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 2: Project 2D features onto 1 Principal Component (maximum variance)
pca = PCA(n_components=1)
X_pca = pca.fit_transform(X_scaled)

print("=== Journey 1: PCA (Unsupervised) ===")
print("Original shape:", X.shape)
print("Reduced shape (1D):", X_pca.shape)
print("Explained variance ratio:", np.round(pca.explained_variance_ratio_, 4))
print("Projected 1D values:\n", np.round(X_pca, 3))
