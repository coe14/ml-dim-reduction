# A. Principal Component Analysis (PCA)

## 1. What Is PCA?
**Principal Component Analysis (PCA)** is an **unsupervised** linear dimensionality reduction algorithm. It transforms a set of possibly correlated input features into a smaller set of uncorrelated orthogonal axes called **Principal Components (PCs)** that capture the **maximum variance (spread)** in the data, **without using class labels (`y`)**.

---

## 2. How PCA Works (Step-by-Step)

1. **Standardize the Dataset:**
   - Center each feature to have mean `0` and scale to unit variance (`StandardScaler`).
   - *Why:* Prevents features with large units (e.g., `0–100` problems) from dominating features with small units (e.g., `1–8` hours).
2. **Compute the Covariance Matrix ($\Sigma$):**
   - Measures how pairs of features vary together across all samples:
     $$\Sigma = \frac{1}{n - 1} X_{\text{scaled}}^T X_{\text{scaled}}$$
3. **Compute Eigenvectors and Eigenvalues:**
   - **Eigenvectors** represent the directions of the new axes (**Principal Components**).
   - **Eigenvalues** represent the amount of variance (information) captured along each axis.
4. **Sort and Select Top $k$ Components:**
   - Rank components from highest eigenvalue to lowest (`PC1` captures the largest variance, `PC2` the second largest perpendicular to `PC1`, and so on).
5. **Project Data onto the New Subspace:**
   - Multiply standardized data by the top $k$ eigenvectors to produce the reduced $k$-dimensional dataset:
     $$Z = X_{\text{scaled}} W_k$$

---

## 3. Worked Example (`pca.py`)
- **Dataset:** 8 students measured by two correlated features: `[study_hours, practice_problems]` (no target labels provided).
- **Reduction:** From **2D** (`(8, 2)`) down to **1D** (`(8, 1)`).
- **Result:** `PC1` runs diagonally along the main trend where higher study hours align with more solved problems, preserving almost all variance in a single feature.

![PCA Example](../../outputs/pca_example.png)

---

## 4. Strengths and Limitations
- **Strengths:** Fast, deterministic, removes feature correlation, works without labeled data.
- **Limitations:** Only captures linear relationships; because it ignores labels `y`, maximum-variance directions do not always separate classes cleanly.
