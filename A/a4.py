# a4 A* Search and Greedy Best-First Search
import heapq
maze = [[0, 0, 0, 0, 1],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 1, 0],
        [0, 1, 0, 0, 0],
        [0, 0, 0, 1, 0]]

def h(a, b):  # Manhattan distance
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def search(start, goal, astar):
    pq, g, parent = [(h(start, goal), start)], {start: 0}, {start: None}
    while pq:
        _, cur = heapq.heappop(pq)
        if cur == goal:
            path = []
            while cur:
                path.append(cur)
                cur = parent[cur]
            return path[::-1]
        x, y = cur
        for n in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]:
            if 0 <= n[0] < 5 and 0 <= n[1] < 5 and maze[n[0]][n[1]] == 0 \
                    and (n not in g or g[cur] + 1 < g[n]):
                g[n], parent[n] = g[cur] + 1, cur
                # A*: g+h, Greedy: h
                f = g[n] + h(n, goal) if astar else h(n, goal)
                heapq.heappush(pq, (f, n))

print("A* path    :", search((0, 0), (4, 4), True))
print("Greedy path:", search((0, 0), (4, 4), False))
