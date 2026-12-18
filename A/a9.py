# a9 Q-Learning Grid Navigation
import random
ROWS, COLS, GOAL = 5, 5, (4, 4)
WALLS = {(1, 1), (1, 2), (3, 0), (3, 1), (3, 3)}
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
Q = {(r, c): [0.0] * 4 for r in range(ROWS) for c in range(COLS)}

def step(s, a):
    r, c = s[0] + MOVES[a][0], s[1] + MOVES[a][1]
    if not (0 <= r < ROWS and 0 <= c < COLS) or (r, c) in WALLS:
        return s, -5  # hit wall
    return (r, c), 10 if (r, c) == GOAL else -1

for episode in range(2000):  # training
    s = (0, 0)
    while s != GOAL:
        if random.random() < 0.3:  # explore
            a = random.randrange(4)
        else:  # exploit
            a = Q[s].index(max(Q[s]))
        s2, reward = step(s, a)
        target = reward if s2 == GOAL else reward + 0.9 * max(Q[s2])
        Q[s][a] += 0.1 * (target - Q[s][a])
        s = s2

s, path = (0, 0), [(0, 0)]  # follow learned policy
while s != GOAL and len(path) < 25:
    s, _ = step(s, Q[s].index(max(Q[s])))
    path.append(s)
print("Learned path:", path)
