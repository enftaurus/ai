# Iterative Deepening Depth First Search (IDDFS)

## Aim
Implement IDDFS and display the depth and the path from the start node to the goal node.

## Theory
IDDFS runs **depth-limited DFS** repeatedly with limits 0, 1, 2, ... until the goal is found.
It combines the advantages of both searches:
- Low memory of DFS: O(b·d)
- Completeness and optimality (fewest edges) of BFS
- Time O(b^d). Shallow nodes are revisited, but most nodes are at the deepest level, so the overhead is small

## Algorithm
```
for depth = 0, 1, 2, ...:
    if DLS(start, goal, depth) finds the goal: return depth, path
DLS(node, limit):
    if node == goal: return found
    if limit == 0: return not found
    for each child: DLS(child, limit - 1)
```

## Graph used
Same tree as BFS/DFS: Start = A, Goal = I (I is at depth 3).

## How to run
```
python iddfs.py
```

## Output
```
Depth 0: visited A
Depth 1: visited A B C
Depth 2: visited A B D E C F G
Depth 3: visited A B D E H C F G I
Goal found at depth: 3
Path: A -> C -> G -> I
```
