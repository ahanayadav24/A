# a3 Maze Solving using BFS and DFS
maze = [[0, 0, 0, 0, 0],
        [1, 1, 0, 1, 1],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0]]  # 0 = path, 1 = wall

def search(start, goal, bfs):
    frontier, seen = [[start]], {start}
    while frontier:
        path = frontier.pop(0) if bfs else frontier.pop()  # queue/stack
        x, y = path[-1]
        if (x, y) == goal:
            return path
        for nx, ny in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]:
            if 0 <= nx < 5 and 0 <= ny < 5 and maze[nx][ny] == 0 \
                    and (nx, ny) not in seen:
                seen.add((nx, ny))
                frontier.append(path + [(nx, ny)])

print("BFS path:", search((0, 0), (4, 4), True))
print("DFS path:", search((0, 0), (4, 4), False))
