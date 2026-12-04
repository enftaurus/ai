from collections import deque

def water_jug(a, b, target):
    q, seen = deque([((0, 0), [(0, 0)])]), {(0, 0)}
    while q:
        (x, y), path = q.popleft()
        if x == target:
            return path
        t1, t2 = min(x, b - y), min(y, a - x)
        for s in [(a, y), (x, b), (0, y), (x, 0), (x - t1, y + t1), (x + t2, y - t2)]:
            if s not in seen:
                seen.add(s)
                q.append((s, path + [s]))

path = water_jug(4, 3, 2)
print("Jug A = 4L, Jug B = 3L, Target = 2L in Jug A")
print("State = (Jug A, Jug B)")
for i, s in enumerate(path):
    print(f"Step {i}: {s}")
