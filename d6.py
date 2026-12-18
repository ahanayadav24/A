# d6 Hashing and Collision Resolution
SIZE = 7
keys = [10, 17, 24]  # all hash to 3

def h(k):
    return k % SIZE

linear = [None] * SIZE  # 1. Linear probing
for k in keys:
    i = h(k)
    while linear[i] is not None:
        i = (i + 1) % SIZE
    linear[i] = k

quadratic = [None] * SIZE  # 2. Quadratic probing
for k in keys:
    j = 0
    while quadratic[(h(k) + j * j) % SIZE] is not None:
        j += 1
    quadratic[(h(k) + j * j) % SIZE] = k

chain = [[] for _ in range(SIZE)]  # 3. Chaining
for k in keys:
    chain[h(k)].append(k)

print("Linear Probing   :", linear)
print("Quadratic Probing:", quadratic)
print("Chaining:")
for i, lst in enumerate(chain):
    print(i, "=>", lst)
