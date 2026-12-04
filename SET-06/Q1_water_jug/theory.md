# Water Jug Problem (State Space Search)

## Aim
Two jugs of capacity 4 L and 3 L, no markings. Get exactly 2 L in the 4-litre jug.

## State space
- **State**: (x, y) = litres in the 4 L jug and the 3 L jug
- **Start**: (0, 0)  **Goal**: (2, y) for any y
- **Rules (operators)**:
  1. Fill 4 L jug → (4, y)
  2. Fill 3 L jug → (x, 3)
  3. Empty 4 L jug → (0, y)
  4. Empty 3 L jug → (x, 0)
  5. Pour 4 L → 3 L until 3 L is full or 4 L is empty
  6. Pour 3 L → 4 L until 4 L is full or 3 L is empty

## Approach
BFS over the state space with a visited set, so the first solution found uses the fewest steps.

## How to run
```
python water_jug.py
```

## Output
```
Step 0: (0, 0)
Step 1: (4, 0)   fill 4L
Step 2: (1, 3)   pour 4L -> 3L
Step 3: (1, 0)   empty 3L
Step 4: (0, 1)   pour 4L -> 3L
Step 5: (4, 1)   fill 4L
Step 6: (2, 3)   pour 4L -> 3L  => 2 L in the 4-litre jug
```
