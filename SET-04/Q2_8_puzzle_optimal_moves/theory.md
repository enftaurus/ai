# 8-Puzzle: Optimal Sequence of Moves (A* Search)

## Aim
Find the optimal (shortest) sequence of moves that transforms an initial 8-puzzle configuration into the goal configuration.

## Theory
A* picks the state with the smallest **f(n) = g(n) + h(n)**:
- g(n) = moves made so far
- h(n) = **Manhattan distance**, the sum of how far each tile is from its goal position (rows + columns)

Manhattan distance never overestimates the real number of moves (it is *admissible*), so A* is guaranteed to return an **optimal** solution, while exploring far fewer states than BFS.

## Algorithm
1. Push (h(start), g=0, start) into a priority queue
2. Pop the state with the lowest f. If it is the goal, return the path
3. Skip it if already expanded; otherwise expand its neighbours with g+1
4. Repeat

## Configuration
```
Start:    Goal:
4 1 3     1 2 3
7 2 6     4 5 6
_ 5 8     7 8 _
```

## How to run
```
python eight_puzzle.py
```

## Output
```
Optimal sequence of moves: Up -> Up -> Right -> Down -> Down -> Right
Solved in 6 moves (optimal, A* with Manhattan distance)
```
