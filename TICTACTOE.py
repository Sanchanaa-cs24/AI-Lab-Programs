
board = [" "] * 9

def display():
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6: print("--+---+--")

def winner(p):
    w = [(0,1,2),(3,4,5),(6,7,8),
         (0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any(all(board[i] == p for i in x) for x in w)

def minimax(agent):
    if winner("O"): return 1
    if winner("X"): return -1
    if " " not in board: return 0
    s = []
    for i in range(9):
        if board[i] == " ":
            board[i] = "O" if agent else "X"
            s.append(minimax(not agent))
            board[i] = " "
    return max(s) if agent else min(s)

def tic_tac_toe():
    for turn in range(9):
        display()
        if turn % 2 == 0:
            p = int(input("Enter position (1-9): ")) - 1
            if p not in range(9) or board[p] != " ":
                print("Invalid move!")
                continue
            board[p] = "X"
        else:
            p = max((i for i in range(9) if board[i] == " "),
                    key=lambda i: (board.__setitem__(i, "O") or minimax(False), board.__setitem__(i, " ")))
            board[p] = "O"
            print("Agent chooses:", p+1)

        if winner("X") or winner("O"):
            display()
            print("You win!" if winner("X") else "Agent wins!")
            return

    display()
    print("Game is a Draw!")

tic_tac_toe()