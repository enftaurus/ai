from collections import deque

MOVES = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]

def valid(m, c):
    return 0 <= m <= 3 and 0 <= c <= 3 and (m == 0 or m >= c) and (3 - m == 0 or 3 - m >= 3 - c)

def solve():
    start, goal = (3, 3, 1), (0, 0, 0)
    q, seen = deque([(start, [start])]), {start}
    while q:
        (m, c, b), path = q.popleft()
        if (m, c, b) == goal:
            return path
        d = -1 if b else 1
        for dm, dc in MOVES:
            s = (m + d * dm, c + d * dc, 1 - b)
            if valid(s[0], s[1]) and s not in seen:
                seen.add(s)
                q.append((s, path + [s]))

for i, (m, c, b) in enumerate(solve()):
    print(f"Step {i}: Left(M={m}, C={c})  Right(M={3-m}, C={3-c})  Boat={'Left' if b else 'Right'}")
