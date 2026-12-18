# d2 Quick Sort and Merge Sort
import random, time

def quick_sort(a):
    if len(a) <= 1:
        return a
    pivot = a[-1]
    left = [x for x in a[:-1] if x < pivot]
    right = [x for x in a[:-1] if x >= pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)

def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]

arr = [38, 27, 43, 3, 9, 82, 10]
print("Quick Sort:", quick_sort(arr))
print("Merge Sort:", merge_sort(arr))
big = [random.randint(0, 10000) for _ in range(10000)]
for sort in (quick_sort, merge_sort):
    t = time.perf_counter()
    sort(big)
    ms = (time.perf_counter() - t) * 1000
    print(sort.__name__, "time:", round(ms, 2), "ms")
