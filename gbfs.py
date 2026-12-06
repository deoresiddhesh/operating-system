from queue import PriorityQueue
graph = {
    'S': ['A', 'B'],
    'A': ['C', 'D'],
    'B': ['D'],
    'C': ['G'],
    'D': ['G'],
    'G': []
}
heuristic = {
    'S': 7,
    'A': 6,
    'B': 2,
    'C': 4,
    'D': 1,
    'G': 0
}
def greedy_best_first(start, goal):
    pq = PriorityQueue()
    # Tuple format: (heuristic_value, current_node, path_taken)
    pq.put((heuristic[start], start, [start]))
    visited = set()

    while not pq.empty():
        h, node, path = pq.get()

        if node == goal:
            return path

        if node in visited:
            continue

        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                pq.put((heuristic[neighbor], neighbor, path + [neighbor]))

    return None

g_path = greedy_best_first('S', 'G')

print("Greedy Best-First Search")
print("Path:", " -> ".join(g_path))
