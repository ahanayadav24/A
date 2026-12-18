# d5 Max Heap Insertion and Deletion
heap = []  # max heap

def insert(x):
    heap.append(x)
    i = len(heap) - 1
    while i > 0:
        p = (i - 1) // 2
        if heap[p] >= heap[i]:
            break
        heap[i], heap[p] = heap[p], heap[i]
        i = p

def delete_root():
    root = heap[0]
    last = heap.pop()
    if heap:
        heap[0] = last
        i = 0
        while True:
            l, r, big = 2 * i + 1, 2 * i + 2, i
            if l < len(heap) and heap[l] > heap[big]:
                big = l
            if r < len(heap) and heap[r] > heap[big]:
                big = r
            if big == i:
                break
            heap[i], heap[big] = heap[big], heap[i]
            i = big
    return root

for x in [40, 20, 50, 10, 30]:
    insert(x)
print("Max Heap:", heap)
print("Deleted root:", delete_root())
print("After delete:", heap)
