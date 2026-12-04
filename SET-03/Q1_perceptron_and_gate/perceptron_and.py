import numpy as np
import matplotlib.pyplot as plt

GATE = "AND"
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([0, 0, 0, 1])

w, b, lr = np.zeros(2), 0.0, 0.1
step = lambda z: 1 if z >= 0 else 0

print(f"Training perceptron for {GATE} gate (learning rate = {lr})")
for epoch in range(1, 21):
    errors = 0
    for xi, target in zip(X, y):
        error = target - step(np.dot(w, xi) + b)
        w = np.round(w + lr * error * xi, 2)
        b = round(b + lr * error, 2)
        errors += abs(error)
    print(f"Epoch {epoch}: w1={w[0]:.1f}, w2={w[1]:.1f}, bias={b:.1f}, errors={errors}")
    if errors == 0:
        break

print(f"\nFinal weights: w1={w[0]:.1f}, w2={w[1]:.1f}, bias={b:.1f}")
print("\nx1 x2 | target predicted")
for xi, target in zip(X, y):
    print(f" {xi[0]}  {xi[1]} |   {target}       {step(np.dot(w, xi) + b)}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Network diagram
nodes = {"x1": (0, 2), "x2": (0, 1), "bias (1)": (0, 0), "Σ → step": (2, 1), "y": (3.4, 1)}
for (name, (px, py)), wt in zip(list(nodes.items())[:3], [w[0], w[1], b]):
    ax1.annotate("", xy=(1.75, 1), xytext=(px + 0.25, py), arrowprops=dict(arrowstyle="->", lw=1.5))
    ax1.text((px + 2) / 2, (py + 1) / 2 + 0.12, f"{wt:.1f}", color="crimson", fontsize=12, ha="center")
ax1.annotate("", xy=(3.15, 1), xytext=(2.3, 1), arrowprops=dict(arrowstyle="->", lw=1.5))
for name, (px, py) in nodes.items():
    ax1.add_patch(plt.Circle((px, py), 0.28, color="lightblue" if px == 0 else "orange", ec="black"))
    ax1.text(px, py, name, ha="center", va="center", fontsize=9)
ax1.set_xlim(-0.6, 4); ax1.set_ylim(-0.6, 2.6); ax1.set_aspect("equal"); ax1.axis("off")
ax1.set_title(f"Perceptron network for {GATE} gate")

# Decision boundary
for xi, target in zip(X, y):
    ax2.scatter(*xi, s=150, c="green" if target else "red", edgecolors="black", zorder=3)
xs = np.linspace(-0.5, 1.5, 10)
ax2.plot(xs, -(w[0] * xs + b) / w[1], "b--", label=f"{w[0]:.1f}·x1 + {w[1]:.1f}·x2 + {b:.1f} = 0")
ax2.scatter([], [], c="green", label="output 1"); ax2.scatter([], [], c="red", label="output 0")
ax2.set_xlim(-0.5, 1.5); ax2.set_ylim(-0.5, 1.5)
ax2.set_xlabel("x1"); ax2.set_ylabel("x2"); ax2.legend(); ax2.grid(alpha=0.3)
ax2.set_title(f"{GATE} gate decision boundary")
plt.tight_layout()
plt.savefig("perceptron_network.png")
print("\nNetwork diagram saved as perceptron_network.png")
plt.show()
