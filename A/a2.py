# a2 8-Puzzle Problem using BFS and DFS
start = (1, 2, 3, 5, 6, 0, 7, 8, 4)  # 0 = blank
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def neighbours(s):
    i = s.index(0)
    r, c = divmod(i, 3)
    result = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        if 0 <= r + dr < 3 and 0 <= c + dc < 3:
            j = (r + dr) * 3 + (c + dc)
            t = list(s)
            t[i], t[j] = t[j], t[i]
            result.append(tuple(t))
    return result

def search(bfs):
    frontier, seen = [(start, 0)], {start}
    while frontier:
        state, depth = frontier.pop(0) if bfs else frontier.pop()
        if state == goal:
            return depth, len(seen)
        for n in neighbours(state):
            if n not in seen and (bfs or depth < 20):  # DFS limit 20
                seen.add(n)
                frontier.append((n, depth + 1))

print("BFS: moves = %d, states seen = %d" % search(True))
print("DFS: moves = %d, states seen = %d" % search(False))
