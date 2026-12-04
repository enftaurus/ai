# k-Means Clustering on the Iris Dataset

## Aim
Group the iris flowers into clusters with the k-Means algorithm.

## Theory
k-Means is **unsupervised**: it never sees the species labels.
1. Choose k initial centroids
2. **Assign** every point to its nearest centroid (Euclidean distance)
3. **Update** each centroid to the mean of its assigned points
4. Repeat 2–3 until the centroids stop moving

It minimises the within-cluster sum of squared errors (SSE / inertia).
The **elbow method** plots SSE for k = 1…10; the bend ("elbow") at k = 3 suggests 3 clusters.

## How to run
```
pip install pandas scikit-learn matplotlib seaborn
python kmeans_iris.py
```

## Output
```
Points per cluster: [62 50 38]
Cluster -> species: {0: 'versicolor', 1: 'setosa', 2: 'virginica'}
Accuracy vs true species: 0.8933
```
Setosa is separated perfectly; some versicolor and virginica overlap.

![k-Means](kmeans_iris.png)

Elbow curve, the clusters found, the actual species, and clusters vs species.
