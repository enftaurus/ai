# 8-Puzzle Problem

## Problem
3×3 board with tiles 1–8 and one blank. Slide tiles into the blank to reach the goal:
```
1 2 3
4 5 6
7 8 _
```

## Approach: A* Search
`f(n) = g(n) + h(n)`
- **g(n)**: number of moves so far
- **h(n)**: Manhattan distance, the sum of each tile's distance from its goal position (admissible, so A* finds the optimal solution)

## Algorithm
1. Put the start state in a priority queue ordered by f
2. Pop the lowest-f state; if it is the goal, return its path
3. Generate neighbours by moving the blank up/down/left/right
4. Push unvisited neighbours with updated f
5. Repeat

## Start state used
```
4 1 3
7 2 6
_ 5 8
```

## How to run
```
python eight_puzzle.py
```

## Output
Prints every board state from start to goal: `Solved in 6 moves`. See `output.txt`.
