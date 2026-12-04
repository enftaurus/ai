import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.metrics import accuracy_score, confusion_matrix

df = pd.read_csv("iris.csv")
X = df.drop("species", axis=1)

km = KMeans(n_clusters=3, n_init=10, random_state=42)
df["cluster"] = km.fit_predict(X)

print("Cluster centroids:")
print(pd.DataFrame(km.cluster_centers_, columns=X.columns).round(3))
print("\nPoints per cluster:", np.bincount(df["cluster"]))

# K-Means does not know the labels; name each cluster by its most common species
mapping = df.groupby("cluster")["species"].agg(lambda s: s.mode()[0]).to_dict()
df["predicted"] = df["cluster"].map(mapping)
print("Cluster -> species:", mapping)
print(f"Accuracy vs true species: {accuracy_score(df['species'], df['predicted']):.4f}")
print(f"Inertia (within-cluster SSE): {km.inertia_:.3f}")

sse = [KMeans(n_clusters=k, n_init=10, random_state=42).fit(X).inertia_ for k in range(1, 11)]

fig, axes = plt.subplots(1, 4, figsize=(24, 5))
axes[0].plot(range(1, 11), sse, marker="o")
axes[0].set_xlabel("k"); axes[0].set_ylabel("SSE"); axes[0].set_title("Elbow method")
sns.scatterplot(data=df, x="petal_length", y="petal_width", hue="cluster", palette="Set1", ax=axes[1], s=60)
axes[1].scatter(km.cluster_centers_[:, 2], km.cluster_centers_[:, 3], c="black", marker="X", s=250, label="centroid")
axes[1].legend(); axes[1].set_title("K-Means clusters")
sns.scatterplot(data=df, x="petal_length", y="petal_width", hue="species", ax=axes[2], s=60)
axes[2].set_title("Actual species")
labels = sorted(df["species"].unique())
sns.heatmap(confusion_matrix(df["species"], df["predicted"], labels=labels), annot=True, fmt="d",
            cmap="Blues", xticklabels=labels, yticklabels=labels, ax=axes[3])
axes[3].set_xlabel("Cluster (as species)"); axes[3].set_ylabel("Actual"); axes[3].set_title("Clusters vs species")
plt.tight_layout()
plt.savefig("kmeans_iris.png")
print("Plots saved as kmeans_iris.png")
plt.show()
