import numpy as np
import matplotlib.pyplot as plt

# 2 inputs -> 2 hidden -> 2 outputs, sigmoid activation (classic worked example)
x = np.array([0.05, 0.10])
target = np.array([0.01, 0.99])
W1 = np.array([[0.15, 0.25],    # column j = weights into hidden neuron j
               [0.20, 0.30]])
b1 = 0.35
W2 = np.array([[0.40, 0.50],    # column j = weights into output neuron j
               [0.45, 0.55]])
b2 = 0.60
lr = 0.5

sigmoid = lambda z: 1 / (1 + np.exp(-z))

def forward():
    h = sigmoid(x @ W1 + b1)
    o = sigmoid(h @ W2 + b2)
    return h, o

np.set_printoptions(precision=6, suppress=True)

# ---------- one iteration explained ----------
h, o = forward()
E = 0.5 * np.sum((target - o) ** 2)
print("FORWARD PASS")
print("Hidden outputs :", h)
print("Network outputs:", o)
print("Targets        :", target)
print(f"Total error E = 1/2 * sum((target - output)^2) = {E:.9f}\n")

d_o = (o - target) * o * (1 - o)          # output layer delta
d_h = (W2 @ d_o) * h * (1 - h)            # hidden layer delta
W2_new = W2 - lr * np.outer(h, d_o)
W1_new = W1 - lr * np.outer(x, d_h)
print("BACKWARD PASS (learning rate = 0.5)")
print("Output deltas:", d_o)
print("Hidden deltas:", d_h)
print("Updated hidden->output weights (w5..w8):\n", W2_new)
print("Updated input->hidden weights (w1..w4):\n", W1_new)
W1, W2 = W1_new, W2_new
h, o = forward()
print(f"Error after 1 update: {0.5 * np.sum((target - o) ** 2):.9f}\n")

# ---------- keep training ----------
errors = []
for epoch in range(1, 10001):
    h, o = forward()
    errors.append(0.5 * np.sum((target - o) ** 2))
    d_o = (o - target) * o * (1 - o)
    d_h = (W2 @ d_o) * h * (1 - h)
    W2 -= lr * np.outer(h, d_o)
    W1 -= lr * np.outer(x, d_h)
    if epoch in (1, 10, 100, 1000, 10000):
        print(f"Epoch {epoch:>5}: error = {errors[-1]:.9f}")
print("Final outputs:", forward()[1], " targets:", target)

plt.plot(errors)
plt.yscale("log")
plt.xlabel("Epoch"); plt.ylabel("Total error (log scale)")
plt.title("Backpropagation: error vs epoch")
plt.grid(alpha=0.3)
plt.savefig("error_graph.png")
print("Graph saved as error_graph.png")
plt.show()
