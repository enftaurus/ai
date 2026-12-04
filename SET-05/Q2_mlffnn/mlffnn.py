import numpy as np
import matplotlib.pyplot as plt

# XOR is not linearly separable, so a single perceptron fails.
# A multi-layer feed-forward network (2 inputs -> 4 hidden -> 1 output) learns it.
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

np.random.seed(1)
W1, b1 = np.random.uniform(-1, 1, (2, 4)), np.zeros((1, 4))
W2, b2 = np.random.uniform(-1, 1, (4, 1)), np.zeros((1, 1))
lr, epochs = 0.5, 10000

sigmoid = lambda z: 1 / (1 + np.exp(-z))

def forward(X):
    h = sigmoid(X @ W1 + b1)
    return h, sigmoid(h @ W2 + b2)

losses = []
for epoch in range(epochs):
    h, out = forward(X)
    loss = np.mean((y - out) ** 2)
    losses.append(loss)
    d_out = (out - y) * out * (1 - out)
    d_h = d_out @ W2.T * h * (1 - h)
    W2 -= lr * h.T @ d_out
    b2 -= lr * d_out.sum(axis=0, keepdims=True)
    W1 -= lr * X.T @ d_h
    b1 -= lr * d_h.sum(axis=0, keepdims=True)
    if epoch % 1000 == 0:
        print(f"Epoch {epoch}: loss = {loss:.4f}")

_, out = forward(X)
print(f"Final loss: {losses[-1]:.4f}\n")
print("x1 x2 | target  output  predicted")
for xi, t, o in zip(X, y, out):
    print(f" {xi[0]}  {xi[1]} |   {t[0]}     {o[0]:.3f}     {int(o[0] > 0.5)}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
ax1.plot(losses)
ax1.set_xlabel("Epoch"); ax1.set_ylabel("Mean squared error"); ax1.set_title("Training loss")
xx, yy = np.meshgrid(np.linspace(-0.5, 1.5, 200), np.linspace(-0.5, 1.5, 200))
_, zz = forward(np.c_[xx.ravel(), yy.ravel()])
ax2.contourf(xx, yy, zz.reshape(xx.shape), levels=20, cmap="RdYlGn", alpha=0.7)
ax2.scatter(X[:, 0], X[:, 1], c=y.ravel(), cmap="RdYlGn", s=200, edgecolors="black")
ax2.set_xlabel("x1"); ax2.set_ylabel("x2"); ax2.set_title("MLFFNN decision regions (XOR)")
plt.tight_layout()
plt.savefig("mlffnn.png")
print("\nPlots saved as mlffnn.png")
plt.show()
