import matplotlib.pyplot as plt
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# Example: 8 students [study_hours, practice_problems] (unsupervised: no labels used)
X = np.array([
    [1.0, 10.0],
    [1.5, 16.0],
    [2.5, 25.0],
    [3.0, 32.0],
    [5.0, 50.0],
    [6.0, 62.0],
    [7.0, 70.0],
    [8.0, 82.0],
])

X_scaled = StandardScaler().fit_transform(X)
pca = PCA(n_components=1)
X_pca_1d = pca.fit_transform(X_scaled)

print("PCA explained variance ratio (1 component):", np.round(pca.explained_variance_ratio_, 4))
print("PCA 1D projected scores:", np.round(X_pca_1d.ravel(), 3))

plt.figure(figsize=(7, 4))
plt.scatter(X[:, 0], X[:, 1], c="royalblue", s=50)
plt.title("PCA Example: Study Hours vs. Practice Problems")
plt.xlabel("Study Hours")
plt.ylabel("Practice Problems")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("outputs/pca_example.png", dpi=150)
print("Saved outputs/pca_example.png")
