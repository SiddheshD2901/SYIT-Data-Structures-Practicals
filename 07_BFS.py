""" Practical 7 - Breadth First Search """

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}
def bfs(start, target):
    visited = [start]
    queue = [start]

    while queue:
        node = queue.pop(0)
        print(node, end=" ")

        if node == target:
            print("\nVertex found")
            return

        for n in graph[node]:
            if n not in visited:
                visited.append(n)
                queue.append(n)

    print("\nVertex not found")

start = input("Enter starting vertex: ")
target = input("Enter vertex to search: ")

bfs(start, target)
