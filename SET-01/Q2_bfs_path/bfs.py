from collections import deque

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

def bfs(start, goal):
    q, visited, parent, order = deque([start]), {start}, {start: None}, []
    while q:
        node = q.popleft()
        order.append(node)
        if node == goal:
            path = []
            while node:
                path.append(node)
                node = parent[node]
            return order, path[::-1]
        for nb in graph[node]:
            if nb not in visited:
                visited.add(nb)
                parent[nb] = node
                q.append(nb)
    return order, None

start, goal = "A", "I"
order, path = bfs(start, goal)
print("Graph:", graph)
print(f"Start = {start}, Goal = {goal}")
print("BFS visit order:", " -> ".join(order))
print("Path from start to goal:", " -> ".join(path) if path else "Not found")
print("Path cost (edges):", len(path) - 1)
