# Breadth First Search (BFS)

## Aim
Implement BFS on a graph and display the path from the start node to the goal node.

## Theory
BFS explores a graph **level by level**: first all neighbours of the start node, then their neighbours, and so on. It uses a **queue (FIFO)**.
- Complete: always finds a solution if one exists
- Optimal: finds the path with the fewest edges (unweighted graph)
- Time and space: O(b^d), where b = branching factor and d = depth of the goal

## Algorithm
1. Put the start node in the queue and mark it visited
2. Remove the front node. If it is the goal, stop
3. Add every unvisited neighbour to the queue, mark it visited and record its parent
4. Repeat until the queue is empty
5. Follow parent links back from the goal to get the path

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
python bfs.py
```

## Output
```
BFS visit order: A -> B -> C -> D -> E -> F -> G -> H -> I
Path from start to goal: A -> C -> G -> I
```
