# Backpropagation: Error and Weight Update

## Aim
Calculate the error of a feed-forward network and update its weights using backpropagation.

## Network (classic worked example)
2 inputs → 2 hidden → 2 outputs, sigmoid activation, learning rate 0.5
- Inputs: x = (0.05, 0.10), targets = (0.01, 0.99)
- Input→hidden weights w1..w4 = 0.15, 0.20, 0.25, 0.30, bias b1 = 0.35
- Hidden→output weights w5..w8 = 0.40, 0.45, 0.50, 0.55, bias b2 = 0.60

## Steps
1. **Forward pass**: h = σ(x·W1 + b1), o = σ(h·W2 + b2)
2. **Error**: E = ½ Σ (target − o)²
3. **Output delta**: δo = (o − target) · o · (1 − o)
4. **Hidden delta**: δh = (W2 · δo) · h · (1 − h)
5. **Update**: w ← w − η · (input to that weight) · δ

All deltas are computed with the old weights before any weight is changed.

## How to run
```
pip install numpy matplotlib
python backpropagation.py
```

## Output
```
Total error E = 0.298371109
Updated hidden->output weights (w5..w8): 0.358916, 0.408666, 0.511301, 0.561370
Error after 1 update: 0.291027774
Epoch 10000: error = 0.000035102
```

![Error graph](error_graph.png)
