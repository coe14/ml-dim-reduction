import matplotlib.pyplot as plt
import numpy as np
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

# Example: 9 students [quiz_score, lab_score] with 3 classes (0, 1, 2)
X = np.array([
    [20.0, 22.0], [25.0, 23.0], [22.0, 26.0],  # Class 0: Beginner
    [50.0, 49.0], [54.0, 52.0], [48.0, 50.0],  # Class 1: Intermediate
    [82.0, 84.0], [86.0, 85.0], [89.0, 87.0],  # Class 2: Advanced
])
y = np.array([0, 0, 0, 1, 1, 1, 2, 2, 2])

lda = LinearDiscriminantAnalysis(n_components=1)
X_lda_1d = lda.fit_transform(X, y)

print("LDA explained variance ratio (1 component):", np.round(lda.explained_variance_ratio_, 4))
print("LDA 1D projected values:", np.round(X_lda_1d.ravel(), 3))

plt.figure(figsize=(7, 4))
plt.scatter(X_lda_1d.ravel(), y, c=y, cmap="viridis", s=60)
plt.title("LDA Example: 1D Class Separation Across 3 Groups")
plt.xlabel("Linear Discriminant 1 (LD1)")
plt.ylabel("Class Label")
plt.yticks([0, 1, 2])
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("outputs/lda_example.png", dpi=150)
print("Saved outputs/lda_example.png")
