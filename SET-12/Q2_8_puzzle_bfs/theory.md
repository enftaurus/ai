# 8-Puzzle using BFS

## Aim
Solve the 8-puzzle with Breadth First Search and output the sequence of moves and the path.

```
Start:    Goal:
1 2 3     1 2 3
4 0 6     4 5 6
7 5 8     7 8 0
```
`0` is the blank tile.

## Theory
- **State**: a 3×3 arrangement of tiles, stored as a tuple of 9 numbers
- **Actions**: move the blank Up, Down, Left or Right (when it stays inside the board)
- **Goal test**: state == goal
- BFS explores states level by level, so the first time it reaches the goal it has used the **minimum number of moves**
- A `seen` set stops BFS from revisiting states

## Algorithm
1. Put (start, path=[start], moves=[]) in a queue
2. Pop the front state. If it is the goal, return its path and moves
3. Generate every neighbour by sliding the blank; enqueue the unseen ones with the move name appended
4. Repeat

## How to run
```
python puzzle_bfs.py
```
To try another puzzle, edit `start` and `goal` at the top of the file.

## Output
```
Sequence of moves (blank tile): Down -> Right
Total moves: 2
```
Full path printed step by step in `output.txt`.
