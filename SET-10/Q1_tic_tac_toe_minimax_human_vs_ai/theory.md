# Tic-Tac-Toe: Human vs AI using Minimax

## Aim
Implement Tic-Tac-Toe where a human player competes against an AI that uses the Minimax algorithm.

## Theory
Minimax searches the full game tree assuming **both players play optimally**.
- AI (X) is the **maximizer**, human (O) is the **minimizer**
- Terminal scores: AI wins = +1, human wins = -1, draw = 0
- At a MAX node take the maximum child score, at a MIN node the minimum
- The AI plays the move with the highest minimax score, so it **never loses**. Best case for the human is a draw

## Algorithm
```
minimax(board, is_max):
    if AI won: return +1
    if human won: return -1
    if board full: return 0
    for each empty cell: place mark, score = minimax(board, not is_max), undo
    return max(scores) if is_max else min(scores)
```

## How to play
```
python tic_tac_toe.py
```
Cells are numbered:
```
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```
You are O and move first; type a cell number on your turn.

## Output
A sample game is in `output.txt` (human played 1, 2, 7, 6, 9 and the game ended in a draw).
