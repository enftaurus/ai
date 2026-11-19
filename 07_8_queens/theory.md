# 8 Queens using Backtracking

## Problem
Place 8 queens on an 8×8 chessboard so that no two queens attack each other (no shared row, column, or diagonal).

## Approach: Backtracking
Place one queen per row. For each row, try every column:
1. If the cell is safe, place the queen and recurse to the next row
2. If no column works, backtrack to the previous row and try its next column
3. When all 8 rows are filled, a solution is found

## Safety check
Queen at `(r, c)` is safe if for every earlier row `i`:
- `board[i] != c` (different column)
- `|board[i] - c| != r - i` (different diagonal)

## Representation
`board[r] = c` means the queen in row r is at column c. Solution found: `[0, 4, 7, 5, 2, 6, 1, 3]`

## How to run
```
python eight_queens.py
```

## Output
```
Solution: [0, 4, 7, 5, 2, 6, 1, 3]
Q * * * * * * *
* * * * Q * * *
* * * * * * * Q
* * * * * Q * *
* * Q * * * * *
* * * * * * Q *
* Q * * * * * *
* * * Q * * * *
```
