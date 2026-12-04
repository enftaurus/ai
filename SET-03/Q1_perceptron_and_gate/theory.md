# Perceptron for the AND Logic Gate

## Aim
Train a single-layer perceptron to implement the AND gate and draw the network.

## Theory
A perceptron computes a weighted sum of inputs plus a bias and applies a **step function**:
```
y = 1 if w1·x1 + w2·x2 + b >= 0 else 0
```
**Perceptron learning rule** (for every training sample):
```
error = target - y
w = w + lr · error · x
b = b + lr · error
```
Training stops when an epoch has zero errors. AND is **linearly separable**, so the perceptron is guaranteed to converge.

## Truth table
| x1 | x2 | AND |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

## How to run
```
pip install numpy matplotlib
python perceptron_and.py
```

## Output
Learning rate 0.1, weights start at 0. Final values and the full training log are in `output.txt`.

![Network](perceptron_network.png)

Left: the network (inputs x1, x2 and bias → summation + step → output) with learned weights. Right: the decision boundary separating output 1 from output 0.
