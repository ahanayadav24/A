# d1 Algorithm Complexity Analysis
import time
print("TIME COMPLEXITY ANALYSIS")
print("n\tTime(ms)")
for n in [1000, 2000, 4000, 8000, 16000]:
    start = time.perf_counter()
    total = 0
    for i in range(n):  # O(n) loop
        total += i
    end = time.perf_counter()
    print(f"{n}\t{(end - start) * 1000:.4f}")
print("When n doubles, time also roughly doubles, so it is O(n).")
