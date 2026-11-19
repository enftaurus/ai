import matplotlib.pyplot as plt

N = 8

def safe(board, r, c):
    return all(board[i] != c and abs(board[i] - c) != r - i for i in range(r))

def solve(board, r):
    if r == N:
        return True
    for c in range(N):
        if safe(board, r, c):
            board[r] = c
            if solve(board, r + 1):
                return True
    return False

board = [-1] * N
solve(board, 0)
for r in range(N):
    print(" ".join("Q" if board[r] == c else "." for c in range(N)))

fig, ax = plt.subplots(figsize=(6, 6))
for r in range(N):
    for c in range(N):
        ax.add_patch(plt.Rectangle((c, N - 1 - r), 1, 1, color="#eee" if (r + c) % 2 == 0 else "#777"))
    ax.text(board[r] + 0.5, N - 0.5 - r, "♛", ha="center", va="center", fontsize=28, color="red")
ax.set_xlim(0, N)
ax.set_ylim(0, N)
ax.set_aspect("equal")
ax.axis("off")
plt.title("8 Queens Solution")
plt.savefig("queens_board.png")
print("Board saved as queens_board.png")
