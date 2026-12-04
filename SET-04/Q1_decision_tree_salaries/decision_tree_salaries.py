import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, confusion_matrix

df = pd.read_csv("salaries.csv")
print("Dataset:\n", df)

X = df.drop("salary_more_then_100k", axis=1)
y = df["salary_more_then_100k"]

encoders = {}
X_enc = X.copy()
for col in X.columns:
    encoders[col] = LabelEncoder()
    X_enc[col] = encoders[col].fit_transform(X[col])
print("\nEncoded features:\n", X_enc)

model = DecisionTreeClassifier(criterion="entropy", random_state=0)
model.fit(X_enc, y)
pred = model.predict(X_enc)
print("\nAccuracy on dataset:", accuracy_score(y, pred))

samples = [["google", "computer programmer", "bachelors"],
           ["google", "computer programmer", "masters"],
           ["abc pharma", "sales executive", "masters"]]
print("\nPredictions:")
for s in samples:
    enc = pd.DataFrame([[encoders[c].transform([v])[0] for c, v in zip(X.columns, s)]], columns=X.columns)
    print(f"{s} -> salary > 100k: {'Yes' if model.predict(enc)[0] else 'No'}")

fig, axes = plt.subplots(1, 3, figsize=(20, 6), gridspec_kw={"width_ratios": [2.2, 1, 1]})
plot_tree(model, feature_names=list(X.columns), class_names=["<=100k", ">100k"],
          filled=True, rounded=True, ax=axes[0], fontsize=8)
axes[0].set_title("Decision Tree (entropy)")
sns.countplot(data=df, x="company", hue="salary_more_then_100k", ax=axes[1], palette="Set2")
axes[1].set_title("Salary > 100k by company")
sns.heatmap(confusion_matrix(y, pred), annot=True, cmap="Blues", ax=axes[2],
            xticklabels=["<=100k", ">100k"], yticklabels=["<=100k", ">100k"])
axes[2].set_xlabel("Predicted"); axes[2].set_ylabel("Actual"); axes[2].set_title("Confusion matrix")
plt.tight_layout()
plt.savefig("decision_tree.png")
print("\nPlots saved as decision_tree.png")
plt.show()
