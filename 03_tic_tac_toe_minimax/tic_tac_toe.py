WIN = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for a, c, d in WIN:
        if b[a] != " " and b[a] == b[c] == b[d]:
            return b[a]
    return None

def minimax(b, is_max):
    w = winner(b)
    if w == "X": return 1
    if w == "O": return -1
    if " " not in b: return 0
    scores = []
    for i in range(9):
        if b[i] == " ":
            b[i] = "X" if is_max else "O"
            scores.append(minimax(b, not is_max))
            b[i] = " "
    return max(scores) if is_max else min(scores)

def best_move(b, p):
    moves = []
    for i in range(9):
        if b[i] == " ":
            b[i] = p
            moves.append((minimax(b, p == "O"), i))
            b[i] = " "
    return max(moves)[1] if p == "X" else min(moves)[1]

def show(b):
    for r in range(3):
        print(" " + " | ".join(b[r*3:r*3+3]))
    print()

b, p = [" "] * 9, "X"
while not winner(b) and " " in b:
    b[best_move(b, p)] = p
    print(f"{p} moves:")
    show(b)
    p = "O" if p == "X" else "X"
print("Result:", winner(b) or "Draw")
