""" Practical 9 - Shortest Path Algorithm """

graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2},
    'E': {'C': 10, 'D': 2}
}
source = input("Enter source vertex: ").upper()
target = input("Enter target vertex: ").upper()
distance = {v: float('inf') for v in graph}
visited = []
distance[source] = 0
while len(visited) < len(graph):
    current = None
    for v in graph:
        if v not in visited:
            if current is None or distance[v] < distance[current]:
                current = v
    if current is None or distance[current] == float('inf'):
        break
    visited.append(current)
    for n, w in graph[current].items():
        new_dist = distance[current] + w
        if new_dist < distance[n]:
            distance[n] = new_dist
if distance[target] == float('inf'):
    print("No path exists")
else:
    print("Shortest distance:", distance[target])
