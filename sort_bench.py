#!/usr/bin/env python3
"""sort_bench - Sorting algorithm benchmarks."""
import sys, argparse, json, random, time, copy

def bubble_sort(arr):
    a = arr[:]; n = len(a)
    for i in range(n):
        for j in range(0, n-i-1):
            if a[j] > a[j+1]: a[j], a[j+1] = a[j+1], a[j]
    return a

def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]; j = i - 1
        while j >= 0 and a[j] > key: a[j+1] = a[j]; j -= 1
        a[j+1] = key
    return a

def merge_sort(arr):
    if len(arr) <= 1: return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid]); right = merge_sort(arr[mid:])
    return _merge(left, right)

def _merge(a, b):
    result = []; i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]: result.append(a[i]); i += 1
        else: result.append(b[j]); j += 1
    return result + a[i:] + b[j:]

def quick_sort(arr):
    if len(arr) <= 1: return arr
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + mid + quick_sort(right)

def main():
    p = argparse.ArgumentParser(description="Sort benchmark")
    p.add_argument("-n", type=int, default=1000)
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()
    random.seed(args.seed)
    data = [random.randint(0, args.n*10) for _ in range(args.n)]
    algos = {"bubble": bubble_sort, "insertion": insertion_sort, "merge": merge_sort, "quick": quick_sort, "builtin": sorted}
    results = []
    for name, fn in algos.items():
        if name in ("bubble","insertion") and args.n > 5000: continue
        t0 = time.time(); fn(data[:]); elapsed = time.time() - t0
        results.append({"algorithm": name, "n": args.n, "time_ms": round(elapsed*1000, 2)})
    results.sort(key=lambda x: x["time_ms"])
    print(json.dumps({"n": args.n, "results": results}, indent=2))

if __name__ == "__main__": main()
