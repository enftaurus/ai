import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def kernel(x0, X, tau):
    # Gaussian weight for every training point, based on distance from query x0
    return np.exp(-np.sum((X - x0) ** 2, axis=1) / (2 * tau ** 2))

def lwr_predict(x0, X, y, tau):
    W = np.diag(kernel(x0, X, tau))
    theta = np.linalg.pinv(X.T @ W @ X) @ X.T @ W @ y
    return x0 @ theta

df = pd.read_csv("tips.csv")
bill, tip = df["total_bill"].values, df["tip"].values
X = np.c_[np.ones(len(bill)), bill]   # add bias column

print("Dataset: tips.csv  (x = total_bill, y = tip),", len(df), "rows")
tau = 5
print(f"\nPredictions with tau = {tau}:")
for b in [10, 20, 30, 40, 50]:
    print(f"total_bill = {b:>2} -> predicted tip = {lwr_predict(np.array([1, b]), X, tip, tau):.2f}")

xs = np.linspace(bill.min(), bill.max(), 200)
plt.figure(figsize=(10, 6))
sns.scatterplot(x=bill, y=tip, color="gray", alpha=0.6, label="data")
for t, c in [(1, "red"), (5, "green"), (20, "blue")]:
    plt.plot(xs, [lwr_predict(np.array([1, v]), X, tip, t) for v in xs], color=c, lw=2, label=f"LWR tau={t}")
plt.xlabel("Total bill"); plt.ylabel("Tip")
plt.title("Locally Weighted Regression on tips dataset")
plt.legend()
plt.savefig("lwr.png")
print("\nPlot saved as lwr.png")
plt.show()
