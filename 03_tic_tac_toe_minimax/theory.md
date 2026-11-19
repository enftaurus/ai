# Tic-Tac-Toe using Minimax

## What it is
Minimax is a decision rule for two-player zero-sum games. It explores every possible move and assumes both players play optimally.

## Key terms
- **MAX player (X)**: tries to maximize the score
- **MIN player (O)**: tries to minimize the score
- **Utility**: +1 if X wins, −1 if O wins, 0 for a draw

## Algorithm
1. If the board is terminal (win/draw), return its utility
2. MAX: try every empty cell, return the maximum score
3. MIN: try every empty cell, return the minimum score
4. Pick the move with the best score for the current player

## How it works here
Both X and O are played by the computer using Minimax. Since both play perfectly, the game always ends in a **Draw**.

## Complexity
O(b^m). For tic-tac-toe, at most 9! ≈ 362,880 sequences.

## How to run
```
python tic_tac_toe.py
```

## Output
Prints the board after each move, ending with `Result: Draw`. See `output.txt`.
