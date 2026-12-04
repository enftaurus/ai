import math

# Game tree of depth 3 (binary). Leaves are scores for the maximizing player.
values = [3, 5, 6, 9, 1, 2, 0, -1]
H = int(math.log2(len(values)))

def alphabeta(depth, idx, is_max, alpha, beta):
    if depth == H:
        return values[idx]
    best = -math.inf if is_max else math.inf
    for i in range(2):
        v = alphabeta(depth + 1, idx * 2 + i, not is_max, alpha, beta)
        if is_max:
            best = max(best, v)
            alpha = max(alpha, best)
        else:
            best = min(best, v)
            beta = min(beta, best)
        if beta <= alpha:
            print(f"Pruned remaining branch at depth {depth + 1} (alpha={alpha}, beta={beta})")
            break
    return best

print("Leaf values:", values)
alpha, scores = -math.inf, []
for i, name in enumerate(["Left", "Right"]):
    v = alphabeta(1, i, False, alpha, math.inf)
    scores.append(v)
    alpha = max(alpha, v)
    print(f"Root move {name}: value = {v}")
best = scores.index(max(scores))
print("Optimal value:", max(scores))
print("Optimal move for MAX:", ["Left", "Right"][best])
