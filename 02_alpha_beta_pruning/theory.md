# Alpha-Beta Pruning

## What it is
An optimization of Minimax that skips (prunes) branches which cannot affect the final decision. Gives the same answer as Minimax but explores fewer nodes.

## Key terms
- **Alpha (α)**: best value MAX can guarantee so far (starts at −∞)
- **Beta (β)**: best value MIN can guarantee so far (starts at +∞)
- **Prune condition**: `β ≤ α` → stop exploring remaining children

## Algorithm
1. MAX node: update `α = max(α, value)`
2. MIN node: update `β = min(β, value)`
3. If `β ≤ α`, cut off remaining children
4. Return the best value to the parent

## Example tree used
Depth 3 binary tree, leaves: `3, 5, 6, 9, 1, 2, 0, -1`. Root is MAX.

## Complexity
- Minimax: O(b^d)
- Alpha-Beta (best ordering): O(b^(d/2))

## How to run
```
python alpha_beta.py
```

## Output
```
Leaf values: [3, 5, 6, 9, 1, 2, 0, -1]
Pruned: alpha=6, beta=5 at depth 3
Pruned: alpha=5, beta=2 at depth 2
Optimal value: 5
```
