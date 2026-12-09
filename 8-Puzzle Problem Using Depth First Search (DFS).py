
def dfs(start, goal):
    stack = [(start, [start])]
    visited = set()

    while stack:
        state, path = stack.pop()

        if state == goal:
            print("Solution Found!")

            print("\nStarting State:")
            for i in range(0, 9, 3):
                print(start[i:i+3])

            print("\nGoal State:")
            for i in range(0, 9, 3):
                print(goal[i:i+3])
            return

        if tuple(state) not in visited:
            visited.add(tuple(state))
            pos = state.index(0)

            for m in [-3, 3, -1, 1]:
                new = pos + m

                if 0 <= new < 9 and not (
                    (m == -1 and pos % 3 == 0) or
                    (m == 1 and pos % 3 == 2)
                ):
                    s = state.copy()
                    s[pos], s[new] = s[new], s[pos]

                    if tuple(s) not in visited:
                        stack.append((s, path + [s]))

    print("No solution found!")

start = [1, 2, 3, 4, 0, 6, 7, 5, 8]
goal = [1, 2, 3, 4, 5, 6, 7, 8, 0]

dfs(start, goal)