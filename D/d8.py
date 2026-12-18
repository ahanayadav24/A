# d8 Dijkstra's Shortest Path Algorithm
graph = {
    "A": {"B": 4, "C": 1},
    "B": {"A": 4, "C": 2, "D": 1},
    "C": {"A": 1, "B": 2, "D": 5},
    "D": {"B": 1, "C": 5, "E": 3},
    "E": {"D": 3},
}

def dijkstra(start):
    dist = {node: float("inf") for node in graph}
    dist[start] = 0
    visited = set()
    while len(visited) < len(graph):
        unvisited = [n for n in graph if n not in visited]
        u = min(unvisited, key=lambda n: dist[n])  # closest node
        visited.add(u)
        for v, w in graph[u].items():  # relaxation
            dist[v] = min(dist[v], dist[u] + w)
    return dist

print("Shortest distances from A:", dijkstra("A"))
