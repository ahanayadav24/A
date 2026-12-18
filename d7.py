# d7 Graph Representation and BFS/DFS Traversal
from collections import deque

V = 5
edges = [(0, 1), (0, 2), (1, 3), (2, 4)]
matrix = [[0] * V for _ in range(V)]
adj = [[] for _ in range(V)]
for u, v in edges:
    matrix[u][v] = matrix[v][u] = 1
    adj[u].append(v)
    adj[v].append(u)

print("Adjacency Matrix:")
for i, row in enumerate(matrix):
    print(i, ":", *row)
print("Adjacency List:")
for i, n in enumerate(adj):
    print(i, "->", n)

def bfs(start):
    visited, queue = [start], deque([start])
    while queue:
        node = queue.popleft()
        for n in adj[node]:
            if n not in visited:
                visited.append(n)
                queue.append(n)
    return visited

def dfs(node, visited):
    visited.append(node)
    for n in adj[node]:
        if n not in visited:
            dfs(n, visited)
    return visited

print("BFS:", *bfs(0))
print("DFS:", *dfs(0, []))
