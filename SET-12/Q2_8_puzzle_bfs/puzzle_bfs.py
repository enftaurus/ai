from collections import deque

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

MOVES = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}

def neighbors(s):
    z = s.index(0)
    r, c = divmod(z, 3)
    for name, (dr, dc) in MOVES.items():
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            l = list(s)
            n = nr * 3 + nc
            l[z], l[n] = l[n], l[z]
            yield name, tuple(l)

def bfs(start, goal):
    q, seen = deque([(start, [start], [])]), {start}
    explored = 0
    while q:
        s, path, moves = q.popleft()
        explored += 1
        if s == goal:
            return path, moves, explored
        for name, n in neighbors(s):
            if n not in seen:
                seen.add(n)
                q.append((n, path + [n], moves + [name]))
    return None, None, explored

def show(s):
    for r in range(3):
        print(" ".join(str(x) for x in s[r*3:r*3+3]))

path, moves, explored = bfs(start, goal)
print("Start:"); show(start)
print("Goal:"); show(goal)
print("\nSequence of moves (blank tile):", " -> ".join(moves))
print("\nPath:")
for i, s in enumerate(path):
    print(f"Step {i}" + (f" (move blank {moves[i-1]})" if i else " (start)"))
    show(s)
    print()
print("Total moves:", len(moves))
print("States explored:", explored)
