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

def dfs(node, goal, visited, path, order):
    visited.add(node)
    path.append(node)
    order.append(node)
    if node == goal:
        return True
    for nb in graph[node]:
        if nb not in visited and dfs(nb, goal, visited, path, order):
            return True
    path.pop()
    return False

start, goal = "A", "I"
path, order = [], []
found = dfs(start, goal, set(), path, order)
print("Graph:", graph)
print(f"Start = {start}, Goal = {goal}")
print("DFS visit order:", " -> ".join(order))
print("Path from start to goal:", " -> ".join(path) if found else "Not found")
