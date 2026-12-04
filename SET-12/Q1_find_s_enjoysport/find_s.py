import pandas as pd

df = pd.read_csv("enjoysport.csv")
print("Training data:\n", df, "\n")

attributes = df.columns[:-1]
h = ["0"] * len(attributes)   # most specific hypothesis
print("Initial hypothesis:", h)

for i, row in df.iterrows():
    if row["enjoysport"] == "yes":
        for j, a in enumerate(attributes):
            if h[j] == "0":
                h[j] = row[a]
            elif h[j] != row[a]:
                h[j] = "?"
        print(f"Example {i + 1} (positive): {h}")
    else:
        print(f"Example {i + 1} (negative): ignored, {h}")

print("\nMost specific hypothesis:", h)
