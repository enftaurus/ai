# Missionaries and Cannibals using BFS

## Problem
3 missionaries and 3 cannibals must cross a river. The boat carries at most 2 people and cannot cross empty. On either bank, cannibals must never outnumber missionaries (when missionaries are present).

## State space
- **State**: (M, C, B) = missionaries and cannibals on the **left** bank, B = 1 if the boat is on the left
- **Start**: (3, 3, 1)  **Goal**: (0, 0, 0)
- **Moves**: boat carries (1,0), (2,0), (0,1), (0,2) or (1,1) missionaries/cannibals
- **Valid state**: 0 ≤ M, C ≤ 3, and on each bank missionaries = 0 or missionaries ≥ cannibals

## Approach
BFS from the start state with a visited set; the first time the goal is dequeued the path has the fewest crossings (11).

## How to run
```
python missionaries_cannibals.py
```

## Output
```
Step 0: Left(M=3, C=3)  Right(M=0, C=0)  Boat=Left
Step 1: Left(M=3, C=1)  Right(M=0, C=2)  Boat=Right
...
Step 11: Left(M=0, C=0)  Right(M=3, C=3)  Boat=Right
```
Full output in `output.txt`.
