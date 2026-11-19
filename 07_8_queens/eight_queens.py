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
print("Solution:", board)
for r in range(N):
    print(" ".join("Q" if board[r] == c else "*" for c in range(N)))
