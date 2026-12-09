
def dls(graph, node, goal, depth, path):
    if node == goal:
        return path

    if depth == 0:
        return None

    for child in graph[node]:
        if child not in path:
            result = dls(graph, child, goal, depth - 1, path + [child])
            if result:
                return result

    return None

def ids(graph, start, goal):
    for depth in range(len(graph)):
        print("Depth Limit:", depth)
        result = dls(graph, start, goal, depth, [start])

        if result:
            print("Goal Found!")
            print("Path:", " -> ".join(result))
            return

    print("Goal not found!")

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

ids(graph, 'A', 'G')