
import random
import math

def conflicts(b):
    c = 0
    for i in range(8):
        for j in range(i+1, 8):
            if abs(b[i]-b[j]) == abs(i-j):
                c += 1
    return c

def simulated_annealing():
    board = [random.randint(0, 7) for _ in range(8)]
    t = 100

    while t > 0.1:
        if conflicts(board) == 0:
            print("Solution Found!")
            for r in range(8):
                print(" ".join("Q" if board[c] == r else "." for c in range(8)))
            return

        new = board.copy()
        col = random.randint(0, 7)
        new[col] = random.randint(0, 7)

        diff = conflicts(board) - conflicts(new)

        if diff > 0 or random.random() < math.exp(diff/t):
            board = new

        t *= 0.99

    print("Solution not found!")

simulated_annealing()