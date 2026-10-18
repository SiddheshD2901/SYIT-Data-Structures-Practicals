""" Practical 8 - Depth First Search """

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}
visited = []

def dfs(node, target):
    visited.append(node)

    if node == target:
        return True

    for n in graph[node]:
        if n not in visited:
            if dfs(n, target):
                return True

    return False

start = input("Enter starting vertex: ")
target = input("Enter vertex to search: ")

found = dfs(start, target)

print("Visited:", " -> ".join(visited))

if found:
    print("Vertex found")
else:
    print("Vertex not found")
