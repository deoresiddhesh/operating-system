from queue import PriorityQueue
graph = {
    'S': [('A', 1), ('B', 4)],
    'A': [('C', 2), ('D', 5)],
    'B': [('D', 1)],
    'C': [('G', 5)],
    'D': [('G', 3)],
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
    # Tuple format: (heuristic_value, current_node, path_taken, actual_cost)
    pq.put((heuristic[start], start, [start], 0))
    visited = set()
    while not pq.empty():
        h, node, path, cost = pq.get()

        if node == goal:
            return path, cost

        if node in visited:
            continue

        visited.add(node)

        for neighbor, weight in graph[node]:
            if neighbor not in visited:
                pq.put((heuristic[neighbor], neighbor, path + [neighbor], cost + weight))

    return None
g_path, g_cost = greedy_best_first('S', 'G')

print("Greedy Best-First Search")
print("Path:", " -> ".join(g_path))
print("Cost:", g_cost)
