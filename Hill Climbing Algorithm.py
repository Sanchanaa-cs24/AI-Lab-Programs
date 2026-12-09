
import random

def conflicts(b):
    c = 0
    for i in range(len(b)):
        for j in range(i+1, len(b)):
            if abs(b[i]-b[j]) == abs(i-j):
                c += 1
    return c

def hill_climbing(n):
    board = [random.randint(0, n-1) for _ in range(n)]

    while True:
        best = board.copy()
        for i in range(n):
            for j in range(n):
                temp = board.copy()
                temp[i] = j
                if conflicts(temp) < conflicts(best):
                    best = temp

        if conflicts(best) == 0:
            print("Solution Found!")
            for r in range(n):
                print(" ".join("Q" if board[c] == r else "." for c in range(n)))
            return

        if conflicts(best) >= conflicts(board):
            print("Local Minimum Reached! No solution found.")
            return

        board = best

n = int(input("Enter N: "))
hill_climbing(n)