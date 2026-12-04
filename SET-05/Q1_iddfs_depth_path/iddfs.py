graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": [],
    "E": ["H"],
    "F": [],
    "G": ["I"],
    "H": [],
    "I": [],
}

def dls(node, goal, limit, path, visited):
    path.append(node)
    visited.append(node)
    if node == goal:
        return True
    if limit > 0:
        for nb in graph[node]:
            if dls(nb, goal, limit - 1, path, visited):
                return True
    path.pop()
    return False

def iddfs(start, goal, max_depth):
    for depth in range(max_depth + 1):
        path, visited = [], []
        found = dls(start, goal, depth, path, visited)
        print(f"Depth {depth}: visited {' '.join(visited)}")
        if found:
            return depth, path
    return None, None

start, goal = "A", "I"
print(f"Start = {start}, Goal = {goal}")
depth, path = iddfs(start, goal, 5)
if path:
    print("Goal found at depth:", depth)
    print("Path:", " -> ".join(path))
else:
    print("Goal not found within max depth")
