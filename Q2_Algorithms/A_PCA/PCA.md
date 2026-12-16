# A. PCA (Principal Component Analysis)

- **Type:** Unsupervised (ignores target labels `y`).
- **How it works:** Standardizes features, finds directions (**Principal Components**) with **maximum variance**, and projects data onto top components.
- **Example (`pca.py`):** Reduces 2D student study features (`study_hours`, `practice_problems`) to 1 principal component and saves `outputs/pca_example.png`.
