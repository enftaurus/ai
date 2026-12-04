# Alpha-Beta Pruning

## Aim
Apply Alpha-Beta pruning to a game tree and determine the optimal move for the maximizing player.

## Theory
Alpha-Beta is Minimax with pruning: it skips branches that cannot change the final decision.
- **α (alpha)**: best value MAX can guarantee so far (starts at -∞)
- **β (beta)**: best value MIN can guarantee so far (starts at +∞)
- MAX node updates α, MIN node updates β
- If **α ≥ β**, the remaining children are pruned

It returns the same answer as Minimax but explores fewer nodes (best case O(b^(d/2))).

## Game tree
```
                MAX
           /           \
         MIN            MIN
        /   \          /    \
      MAX   MAX      MAX    MAX
      / \   / \      / \    / \
     3   5 6   9    1   2  0  -1
```

## How to run
```
python alpha_beta.py
```

## Output
```
Pruned remaining branch at depth 3 (alpha=6, beta=5)
Root move Left: value = 5
Pruned remaining branch at depth 2 (alpha=5, beta=2)
Root move Right: value = 2
Optimal value: 5
Optimal move for MAX: Left
```
Leaf 9 and the whole right MAX subtree (0, -1) are never evaluated.
