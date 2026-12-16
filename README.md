# REHIMA YESUF | ID: 1624/16 | SECTION A

---

# Dimensionality Reduction: Two Core Algorithms (PCA & LDA)

## Assignment Question
> Dimensionality reduction has two main algorithms: what are they, how do they work, and what is an example of each?

---

## Repository Structure
- [`Q1_Purposes/Purposes_and_Examples.md`](Q1_Purposes/Purposes_and_Examples.md) — Detailed purposes of dimensionality reduction with real-world examples and summary table.
- [`Q2_Algorithms/A_PCA/PCA.md`](Q2_Algorithms/A_PCA/PCA.md) & [`pca.py`](Q2_Algorithms/A_PCA/pca.py) — **PCA (Principal Component Analysis)**: unsupervised algorithm theory, steps, math intuition, and worked example.
- [`Q2_Algorithms/B_LDA/LDA.md`](Q2_Algorithms/B_LDA/LDA.md) & [`lda.py`](Q2_Algorithms/B_LDA/lda.py) — **LDA (Linear Discriminant Analysis)**: supervised algorithm theory, steps, math intuition, and worked example.
- `outputs/` — Generated visualizations (`pca_example.png` and `lda_example.png`).

---

## 1. PCA (Principal Component Analysis) — Unsupervised
- **What it is:** An **unsupervised** linear technique that reduces correlated features into uncorrelated **Principal Components** capturing the **maximum variance**, without using labels (`y`).
- **How it works:** Standardize features $\rightarrow$ compute covariance matrix $\rightarrow$ compute eigenvectors & eigenvalues $\rightarrow$ project data onto top-$k$ variance directions.
- **Worked Example (`Q2_Algorithms/A_PCA/pca.py`):** Compresses 2D student study data (`[study_hours, practice_problems]`) into 1 Principal Component.

![PCA Example](outputs/pca_example.png)

---

## 2. LDA (Linear Discriminant Analysis) — Supervised
- **What it is:** A **supervised** linear technique that uses class labels (`y`) to find **Linear Discriminants** that **maximize class separation** while **minimizing within-class spread**.
- **How it works:** Compute class means & global mean $\rightarrow$ compute within-class scatter ($S_W$) & between-class scatter ($S_B$) $\rightarrow$ maximize $S_W^{-1} S_B$ $\rightarrow$ project onto up to $C - 1$ discriminants.
- **Worked Example (`Q2_Algorithms/B_LDA/lda.py`):** Separates 3 student readiness classes (`0`, `1`, `2`) from `[quiz_score, lab_score]` onto 1 Linear Discriminant.

![LDA Example](outputs/lda_example.png)

---

## 3. Side-by-Side Comparison: PCA vs. LDA

| Feature | PCA | LDA |
| :--- | :--- | :--- |
| **Learning Paradigm** | Unsupervised (ignores `y`) | Supervised (requires `y`) |
| **Optimization Goal** | Maximize total variance | Maximize between-class / within-class scatter ratio |
| **Maximum Components** | Up to number of features ($d$) | At most `number of classes - 1` ($C - 1$) |
| **Best Use Case** | Compression, denoising, exploratory visualization | Supervised classification feature extraction |
