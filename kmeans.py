# K-Means Clustering from Scratch (Pure Python)

"""
Steps:
1. Load dataset (2D points).
2. Initialize random cluster centers.
3. Assign each point to nearest cluster.
4. Update cluster centers (mean of assigned points).
5. Repeat until convergence.
"""

import random

# Data Sets

# Example 2D dataset (x, y points)
points = [
    [1, 2], [2, 1], [3, 2],
    [8, 8], [9, 8], [8, 9],
    [5, 5], [6, 6], [7, 7]
]


# ----------------------------
# Step 1: Distance function
# ----------------------------
def euclidean_distance(p1, p2):
    """Calculate Euclidean distance between 2 points."""
    return ((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2) ** 0.5


# ----------------------------
# Step 2: Initialize centers
# ----------------------------
def initialize_centers(points, k):
    """Randomly pick k points as initial centers."""
    return random.sample(points, k)


# ----------------------------
# Step 3: Assign points to clusters
# ----------------------------
def assign_clusters(points, centers):
    clusters = [[] for _ in centers]
    for p in points:
        distances = [euclidean_distance(p, c) for c in centers]
        cluster_index = distances.index(min(distances))
        clusters[cluster_index].append(p)
    return clusters


# ----------------------------
# Step 4: Update centers
# ----------------------------
def update_centers(clusters):
    new_centers = []
    for cluster in clusters:
        if cluster:  # avoid division by zero
            x_mean = sum(p[0] for p in cluster) / len(cluster)
            y_mean = sum(p[1] for p in cluster) / len(cluster)
            new_centers.append([x_mean, y_mean])
    return new_centers


# ----------------------------
# Step 5: K-Means Algorithm
# ----------------------------
def kmeans(points, k, max_iterations=100):
    centers = initialize_centers(points, k)

    for _ in range(max_iterations):
        clusters = assign_clusters(points, centers)
        new_centers = update_centers(clusters)

        if new_centers == centers:  # convergence
            break
        centers = new_centers

    return clusters, centers


# ----------------------------
# Main Execution
# ----------------------------
if __name__ == "__main__":
    k = 3  # number of clusters
    clusters, centers = kmeans(points, k)

    print(f"Final Centers: {centers}")
    for i, cluster in enumerate(clusters):
        print(f"\nCluster {i+1}: {cluster}")
