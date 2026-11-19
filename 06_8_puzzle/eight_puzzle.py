import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def h(s):
    return sum(abs(i // 3 - (v - 1) // 3) + abs(i % 3 - (v - 1) % 3) for i, v in enumerate(s) if v)

def neighbors(s):
    z = s.index(0)
    r, c = divmod(z, 3)
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            l = list(s)
            n = nr * 3 + nc
            l[z], l[n] = l[n], l[z]
            yield tuple(l)

def astar(start):
    pq, seen = [(h(start), 0, start, [start])], set()
    while pq:
        _, g, s, path = heapq.heappop(pq)
        if s == GOAL:
            return path
        if s in seen:
            continue
        seen.add(s)
        for n in neighbors(s):
            if n not in seen:
                heapq.heappush(pq, (g + 1 + h(n), g + 1, n, path + [n]))

start = (4, 1, 3, 7, 2, 6, 0, 5, 8)
path = astar(start)
for i, s in enumerate(path):
    print(f"Step {i}:")
    for r in range(3):
        print(" ".join(str(x) if x else "_" for x in s[r*3:r*3+3]))
    print()
print("Solved in", len(path) - 1, "moves")
