""" Practical 6 - Adjacency Matrix of a Graph """

vertices = int(input("Enter number of vertices: "))
matrix = [[0 for i in range(vertices)] for j in range(vertices)]
edges = int(input("Enter number of edges: "))

print("Enter each edge (u v):")
for i in range(edges):
    u, v = map(int, input().split())
    matrix[u][v] = 1
    matrix[v][u] = 1  # Remove this line for a directed graph

print("\nAdjacency Matrix:")
for row in matrix:
    print(row)
