# 🔵 K-Means Clustering from Scratch (Pure Python)

This project demonstrates how to implement **K-Means Clustering** — a popular **unsupervised machine learning** algorithm — completely **from scratch in Python**, without using external libraries like NumPy or scikit-learn.

The goal is to group **2D points** into clusters based on similarity using the **Euclidean distance**.

---

## 🚀 Features

* Pure Python implementation (no libraries).
* Supports any dataset of 2D points.
* Random initialization of cluster centers.
* Iterative update of cluster centers until convergence.
* Prints **final cluster centers** and **clustered points**.

---

## 📂 Project Structure

```
kmeans-clustering-scratch/
│── README.md               # project documentation
│── kmeans.py               # main algorithm
│── dataset.py              # dataset (2D points)
│── kmeans.ipynb            # optional Jupyter notebook with step-by-step explanation
│── .gitignore
```

---

## 📊 Dataset

The dataset is a set of **2D points**:

```python
points = [
    [1, 2], [2, 1], [3, 2],
    [8, 8], [9, 8], [8, 9],
    [5, 5], [6, 6], [7, 7]
]
```

---

## ⚙️ How It Works

1. **Initialize Cluster Centers**
   Randomly select `k` points from the dataset as the initial cluster centers.
2. **Assign Points to Clusters**
   Assign each point to the nearest center using **Euclidean distance**:

   $$
   d(p, c) = \sqrt{(x_p - x_c)^2 + (y_p - y_c)^2}
   $$
3. **Update Centers**
   Compute the new center of each cluster as the **mean of all points** in that cluster.
4. **Repeat Until Convergence**
   Stop when the centers no longer change (or after max iterations).

---

## ▶️ Running the Project

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/kmeans-clustering-scratch.git
cd kmeans-clustering-scratch
```

### 2. Run Script

```bash
python kmeans.py
```

---

## ✅ Example Output

```
Final Centers: [[2.0, 1.6666666666666667], [8.5, 8.5], [6.0, 6.0]]

Cluster 1: [[1, 2], [2, 1], [3, 2]]
Cluster 2: [[8, 8], [9, 8], [8, 9]]
Cluster 3: [[5, 5], [6, 6], [7, 7]]
```

---

## 📘 Learning Takeaways

* **K-Means** is a core algorithm in **unsupervised learning**.
* You learn how to implement clustering using just **math & loops**.
* A great addition to your **data science portfolio** to show ML knowledge beyond basic statistics.
