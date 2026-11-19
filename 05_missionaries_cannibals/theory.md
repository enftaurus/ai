# Missionaries and Cannibals Problem

## Problem
3 missionaries and 3 cannibals must cross a river using a boat that holds at most 2 people. On either bank, cannibals must never outnumber missionaries (if missionaries are present).

## State space
State = `(M, C, B)`: missionaries and cannibals on the left bank, and boat side (1 = left, 0 = right).
- Start: `(3, 3, 1)`
- Goal: `(0, 0, 0)`

## Possible moves (boat load)
`(1,0) (2,0) (0,1) (0,2) (1,1)`

## Valid state
Counts between 0–3, and on each bank `M == 0 or M >= C`.

## Approach
**BFS** over valid states, gives the minimum 11 crossings.

## How to run
```
python missionaries_cannibals.py
```

## Output
Prints all 11 steps with both banks and boat position. See `output.txt`.
