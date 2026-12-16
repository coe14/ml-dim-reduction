# REHIMA YESUF | ID: 1624/16 | SECTION A

---

# Dimensionality Reduction: Two Core Algorithms (PCA & LDA)

## Assignment Question
> Dimensionality reduction has two main algorithms: what are they, how do they work, and what is an example of each?

---

## Project Structure
- `Q1_Purposes/Purposes_and_Examples.md` — Why dimensionality reduction is used.
- `Q2_Algorithms/A_PCA/` — **PCA (Principal Component Analysis)**: explanation (`PCA.md`) and worked code (`pca.py`).
- `Q2_Algorithms/B_LDA/` — **LDA (Linear Discriminant Analysis)**: explanation (`LDA.md`) and worked code (`lda.py`).
- `outputs/` — Generated plots (`pca_example.png` and `lda_example.png`).

---

## 1. PCA (Principal Component Analysis) — Unsupervised

### What It Is
**PCA** is an **unsupervised** linear dimensionality reduction algorithm that transforms correlated features into a smaller set of uncorrelated axes called **Principal Components** without using class labels (`y`).

### How It Works
1. **Standardize features:** Scale input features so variables with larger numeric ranges do not dominate variance.
2. **Compute covariance/variance structure:** Measure how pairs of features vary together across samples.
3. **Find eigenvectors and eigenvalues:** Identify principal directions (eigenvectors) and how much variance each carries (eigenvalues).
4. **Select top components and project:** Keep the components with the **maximum variance** and project the dataset onto them.

### Worked Example (`Q2_Algorithms/A_PCA/pca.py`)
- Uses 8 students with `[study_hours, practice_problems]` without class labels.
- Reduces 2D student study features into 1 Principal Component capturing maximum spread.

![PCA Example](outputs/pca_example.png)

---

## 2. LDA (Linear Discriminant Analysis) — Supervised

### What It Is
**LDA** is a **supervised** linear dimensionality reduction algorithm that uses class labels (`y`) to find projection axes called **Linear Discriminants** that separate known classes as clearly as possible.

### How It Works
1. **Compute class means and global mean:** Calculate the feature mean for each class and across all samples.
2. **Measure within-class and between-class scatter:** Track spread inside each class alongside distance between class centers.
3. **Maximize class separability:** Find projection directions that **maximize separation between classes** while keeping points inside each class tightly grouped (at most `C - 1` components for `C` classes).

### Worked Example (`Q2_Algorithms/B_LDA/lda.py`)
- Uses 9 students with `[quiz_score, lab_score]` across 3 readiness classes (`0`, `1`, `2`).
- Projects labeled student data onto 1 Linear Discriminant to separate groups.

![LDA Example](outputs/lda_example.png)

---

## Quick Comparison: PCA vs. LDA

| Feature | PCA | LDA |
| :--- | :--- | :--- |
| **Learning Type** | Unsupervised (ignores `y`) | Supervised (uses `y`) |
| **Main Goal** | Maximize total variance | Maximize class separation |
| **Max Components** | Up to number of features | At most `classes - 1` |
