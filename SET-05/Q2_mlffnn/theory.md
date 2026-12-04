# Multi-Layer Feed Forward Neural Network (MLFFNN)

## Aim
Train a multi-layer feed-forward neural network on suitable data and predict the output.

## Data
The **XOR** problem. It is not linearly separable, so a single perceptron cannot learn it, but a network with a hidden layer can.

| x1 | x2 | XOR |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

## Network
2 inputs → 4 hidden neurons (sigmoid) → 1 output (sigmoid). Written from scratch in NumPy.

## Training (backpropagation)
1. **Forward**: h = σ(X·W1 + b1), out = σ(h·W2 + b2)
2. **Error**: MSE = mean((y − out)²)
3. **Backward**: δout = (out − y)·out·(1 − out), δh = δout·W2ᵀ·h·(1 − h)
4. **Update**: W ← W − lr · (input)ᵀ · δ, learning rate 0.5, 10,000 epochs

## How to run
```
pip install numpy matplotlib
python mlffnn.py
```

## Output
```
x1 x2 | target  output  predicted
 0  0 |   0     0.015     0
 0  1 |   1     0.981     1
 1  0 |   1     0.988     1
 1  1 |   0     0.020     0
```

![MLFFNN](mlffnn.png)

Left: loss falling during training. Right: the non-linear decision regions learned for XOR.
