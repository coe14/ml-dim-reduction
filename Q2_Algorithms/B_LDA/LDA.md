# B. Linear Discriminant Analysis (LDA)

## 1. What Is LDA?
**Linear Discriminant Analysis (LDA)** is a **supervised** linear dimensionality reduction algorithm. Unlike PCA, LDA explicitly uses **class labels (`y`)** to find projection axes called **Linear Discriminants (LDs)** that **maximize separation between different classes** while **minimizing spread within each individual class**.

---

## 2. How LDA Works (Step-by-Step)

1. **Compute Class Means and Global Mean:**
   - Calculate the mean feature vector $\mu_c$ for each class $c$, and the overall mean $\mu$ across the entire dataset.
2. **Compute Within-Class Scatter Matrix ($S_W$):**
   - Measures how tightly samples cluster around their own class mean (smaller $S_W$ means compact, clean classes):
     $$S_W = \sum_{c=1}^{C} \sum_{x \in c} (x - \mu_c)(x - \mu_c)^T$$
3. **Compute Between-Class Scatter Matrix ($S_B$):**
   - Measures how far apart the class centers $\mu_c$ sit from the overall mean $\mu$, weighted by sample count $N_c$:
     $$S_B = \sum_{c=1}^{C} N_c (\mu_c - \mu)(\mu_c - \mu)^T$$
4. **Solve the Generalized Eigenvalue Problem:**
   - Maximize the ratio of between-class separation to within-class scatter by finding eigenvectors of $S_W^{-1} S_B$.
5. **Select up to $C - 1$ Components and Project:**
   - For $C$ classes, LDA produces at most **$C - 1$** linear discriminants (e.g., 3 classes $\rightarrow$ at most 2 components).

---

## 3. Worked Example (`lda.py`)
- **Dataset:** 9 students measured by `[quiz_score, lab_score]` labeled into **3 readiness classes**:
  - `Class 0`: Beginner (`~20–26`)
  - `Class 1`: Intermediate (`~48–54`)
  - `Class 2`: Advanced (`~82–89`)
- **Reduction:** From **2D** (`(9, 2)`) down to **1D** (`(9, 1)`) using `LinearDiscriminantAnalysis(n_components=1)`.
- **Result:** All 3 classes separate cleanly along `LD1` with tight within-class grouping.

![LDA Example](../../outputs/lda_example.png)

---

## 4. Strengths and Limitations
- **Strengths:** Directly optimizes class separability for classification tasks; reduces noise irrelevant to class boundaries.
- **Limitations:** Requires labeled data (`y`); limited to at most `C - 1` components; assumes classes share roughly similar covariance structure.
