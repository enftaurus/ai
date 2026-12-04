# Depth First Search (DFS)

## Aim
Implement DFS and display the path from the start node to the goal node.

## Theory
DFS goes **as deep as possible** along one branch before backtracking. It uses a **stack** (here, recursion).
- Not optimal: the path found may not be the shortest
- Complete only on finite graphs (visited set prevents loops)
- Time O(b^m), space O(b·m), where m = maximum depth. It needs much less memory than BFS

## Algorithm
1. Mark the current node visited and add it to the path
2. If it is the goal, stop
3. For each unvisited neighbour, recurse; if the recursion finds the goal, stop
4. If no neighbour leads to the goal, remove the node from the path (backtrack)

## Graph used
```
        A
      /   \
     B     C
    / \   / \
   D   E F   G
       |     |
       H     I
```
Start = A, Goal = I

## How to run
```
python dfs.py
```

## Output
```
DFS visit order: A -> B -> D -> E -> H -> C -> F -> G -> I
Path from start to goal: A -> C -> G -> I
```
DFS fully explores the left subtree (B, D, E, H) before trying C.
