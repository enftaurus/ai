import math

def alphabeta(depth, idx, is_max, values, alpha, beta, h):
    if depth == h:
        return values[idx]
    best = -math.inf if is_max else math.inf
    for i in range(2):
        v = alphabeta(depth + 1, idx * 2 + i, not is_max, values, alpha, beta, h)
        if is_max:
            best = max(best, v)
            alpha = max(alpha, best)
        else:
            best = min(best, v)
            beta = min(beta, best)
        if beta <= alpha:
            print(f"Pruned: alpha={alpha}, beta={beta} at depth {depth + 1}")
            break
    return best

values = [3, 5, 6, 9, 1, 2, 0, -1]
h = int(math.log2(len(values)))
print("Leaf values:", values)
print("Optimal value:", alphabeta(0, 0, True, values, -math.inf, math.inf, h))
