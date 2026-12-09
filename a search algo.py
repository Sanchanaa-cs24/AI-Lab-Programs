
def astar(graph, h, start, goal):
    open_list = [(h[start], 0, start, [start])]
    visited = set()

    while open_list:
        open_list.sort()
        f, g, node, path = open_list.pop(0)

        if node == goal:
            print("Goal Found!")
            print("Path:", " -> ".join(path))
            print("Total Cost:", g)
            return

        if node not in visited:
            visited.add(node)

            for child, cost in graph[node]:
                if child not in visited:
                    new_g = g + cost
                    new_f = new_g + h[child]
                    open_list.append((new_f, new_g, child, path + [child]))

    print("No Path Found!")

graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 1)],
    'C': [('F', 5)],
    'D': [],
    'E': [('G', 2)],
    'F': [('G', 2)],
    'G': []
}

h = {'A': 4, 'B': 3, 'C': 4, 'D': 2,
     'E': 1, 'F': 2, 'G': 0}

astar(graph, h, 'A', 'G')