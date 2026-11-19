# Water Jug Problem

## Problem
Two jugs of capacity 4L (A) and 3L (B), no markings. Measure exactly 2L in either jug.

## State space
State = `(x, y)` where x = water in A, y = water in B. Start `(0,0)`, goal: `x == 2` or `y == 2`.

## Production rules
1. Fill A → `(4, y)`
2. Fill B → `(x, 3)`
3. Empty A → `(0, y)`
4. Empty B → `(x, 0)`
5. Pour A → B
6. Pour B → A

## Approach
**Breadth-First Search (BFS)** with a visited set. BFS gives the shortest sequence of steps.

## How to run
```
python water_jug.py
```

## Output
```
Step 0: (0, 0)
Step 1: (0, 3)   Fill B
Step 2: (3, 0)   Pour B → A
Step 3: (3, 3)   Fill B
Step 4: (4, 2)   Pour B → A  → B has 2L
```
