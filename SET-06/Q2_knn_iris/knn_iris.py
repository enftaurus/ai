import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

df = pd.read_csv("iris.csv")
X, y = df.drop("species", axis=1), df["species"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

k = 3
knn = KNeighborsClassifier(n_neighbors=k)
knn.fit(X_train, y_train)
pred = knn.predict(X_test)

print(f"k = {k}, training samples = {len(X_train)}, test samples = {len(X_test)}\n")
print("Actual        Predicted     Result")
for a, p in zip(y_test, pred):
    print(f"{a:<13} {p:<13} {'Correct' if a == p else 'Wrong'}")
print(f"\nAccuracy: {accuracy_score(y_test, pred):.4f}\n")
print(classification_report(y_test, pred))

ks = range(1, 26)
accs = [accuracy_score(y_test, KNeighborsClassifier(n_neighbors=i).fit(X_train, y_train).predict(X_test)) for i in ks]

fig, axes = plt.subplots(1, 3, figsize=(18, 5))
sns.scatterplot(data=df, x="petal_length", y="petal_width", hue="species", ax=axes[0], s=60)
axes[0].set_title("Iris dataset")
labels = sorted(y.unique())
sns.heatmap(confusion_matrix(y_test, pred, labels=labels), annot=True, cmap="Blues",
            xticklabels=labels, yticklabels=labels, ax=axes[1])
axes[1].set_xlabel("Predicted"); axes[1].set_ylabel("Actual"); axes[1].set_title(f"Confusion matrix (k={k})")
axes[2].plot(ks, accs, marker="o")
axes[2].set_xlabel("k"); axes[2].set_ylabel("Test accuracy"); axes[2].set_title("Accuracy vs k")
plt.tight_layout()
plt.savefig("knn_iris.png")
print("Plots saved as knn_iris.png")
plt.show()
