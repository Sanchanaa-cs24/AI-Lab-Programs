
import heapq

def manhattan(s, goal):
    d = 0
    for i in range(9):
        if s[i] != 0:
            j = goal.index(s[i])
            d += abs(i//3 - j//3) + abs(i%3 - j%3)
    return d

def astar(start, goal):
    q = [(manhattan(start, goal), 0, start, [start])]
    visited = set()

    while q:
        f, g, s, path = heapq.heappop(q)

        if s == goal:
            print("Solution Found!")
            print("Moves:", len(path)-1)
            print("Path:")
            for p in path:
                for i in range(0, 9, 3):
                    print(p[i:i+3])
                print()
            return

        if tuple(s) in visited:
            continue
        visited.add(tuple(s))

        pos = s.index(0)
        for m in [-3, 3, -1, 1]:
            n = pos + m
            if 0 <= n < 9 and not (
                (m == -1 and pos % 3 == 0) or
                (m == 1 and pos % 3 == 2)
            ):
                t = s.copy()
                t[pos], t[n] = t[n], t[pos]
                if tuple(t) not in visited:
                    heapq.heappush(q, (
                        g + 1 + manhattan(t, goal),
                        g + 1, t, path + [t]
                    ))

    print("No solution found!")

start = [1, 2, 3, 4, 0, 6, 7, 5, 8]
goal = [1, 2, 3, 4, 5, 6, 7, 8, 0]

astar(start, goal)