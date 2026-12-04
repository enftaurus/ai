import heapq

start = (4, 1, 3,
         7, 2, 6,
         0, 5, 8)
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

MOVES = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}

def h(s):
    # Manhattan distance of every tile from its goal position
    return sum(abs(i // 3 - (v - 1) // 3) + abs(i % 3 - (v - 1) % 3) for i, v in enumerate(s) if v)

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

def astar(start):
    pq, seen = [(h(start), 0, start, [start], [])], set()
    while pq:
        f, g, s, path, moves = heapq.heappop(pq)
        if s == goal:
            return path, moves
        if s in seen:
            continue
        seen.add(s)
        for name, n in neighbors(s):
            if n not in seen:
                heapq.heappush(pq, (g + 1 + h(n), g + 1, n, path + [n], moves + [name]))
    return None, None

path, moves = astar(start)
for i, s in enumerate(path):
    print(f"Step {i}" + (f": move blank {moves[i-1]}" if i else ": start"))
    for r in range(3):
        print(" ".join(str(x) if x else "_" for x in s[r*3:r*3+3]))
    print()
print("Optimal sequence of moves:", " -> ".join(moves))
print("Solved in", len(moves), "moves (optimal, A* with Manhattan distance)")
