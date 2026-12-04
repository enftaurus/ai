WIN = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
HUMAN, AI = "O", "X"

def winner(b):
    for a, c, d in WIN:
        if b[a] != " " and b[a] == b[c] == b[d]:
            return b[a]
    return None

def minimax(b, is_max):
    w = winner(b)
    if w == AI: return 1
    if w == HUMAN: return -1
    if " " not in b: return 0
    best = -2 if is_max else 2
    for i in range(9):
        if b[i] == " ":
            b[i] = AI if is_max else HUMAN
            score = minimax(b, not is_max)
            b[i] = " "
            best = max(best, score) if is_max else min(best, score)
    return best

def ai_move(b):
    best, move = -2, None
    for i in range(9):
        if b[i] == " ":
            b[i] = AI
            score = minimax(b, False)
            b[i] = " "
            if score > best:
                best, move = score, i
    return move

def show(b):
    print()
    for r in range(3):
        print(" " + " | ".join(b[r*3:r*3+3]))
        if r < 2: print("---+---+---")
    print()

b = [" "] * 9
print("You are O, AI is X. Cells are numbered 1-9:")
print(" 1 | 2 | 3\n---+---+---\n 4 | 5 | 6\n---+---+---\n 7 | 8 | 9")
turn = HUMAN
while not winner(b) and " " in b:
    if turn == HUMAN:
        m = input("Your move (1-9): ").strip()
        if not m.isdigit() or not 1 <= int(m) <= 9 or b[int(m) - 1] != " ":
            print("Invalid move, try again.")
            continue
        b[int(m) - 1] = HUMAN
        print(f"You played {m}")
    else:
        m = ai_move(b)
        b[m] = AI
        print(f"AI played {m + 1}")
    show(b)
    turn = AI if turn == HUMAN else HUMAN

w = winner(b)
print("AI wins!" if w == AI else "You win!" if w == HUMAN else "It's a draw!")
