import time
import random
import copy

# Set random seed for reproducibility
random.seed(42)

# Insertion Sort Implementation
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# Merge Sort Implementation
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

# Quick Sort Implementation (Lomuto partition, pivot is last element)
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

# Timing Utility
def measure_time(sort_func, arr):
    arr_copy = arr.copy()
    start = time.perf_counter()
    if sort_func == merge_sort:
        arr_copy = sort_func(arr_copy)
    elif sort_func == quick_sort:
        sort_func(arr_copy, 0, len(arr_copy) - 1)
    else:
        sort_func(arr_copy)
    end = time.perf_counter()
    return (end - start) * 1000  # in milliseconds

# Dataset Generators
def generate_random(n):
    return [random.randint(1, 100000) for _ in range(n)]

def generate_sorted(n):
    return list(range(1, n + 1))

def generate_reverse_sorted(n):
    return list(range(n, 0, -1))

# Main Execution
if __name__ == "__main__":
    sizes = [1000, 5000, 10000]
    types = ['random', 'sorted', 'reverse']
    generators = {
        'random': generate_random,
        'sorted': generate_sorted,
        'reverse': generate_reverse_sorted
    }
    sorts = {
        'Insertion Sort': insertion_sort,
        'Merge Sort': merge_sort,
        'Quick Sort': quick_sort
    }

    # Correctness Check
    test_arr = [5, 2, 9, 1, 5, 6]
    print("Correctness Check:")
    for name, sort_func in sorts.items():
        arr_copy = test_arr.copy()
        if sort_func == merge_sort:
            sorted_arr = sort_func(arr_copy)
        elif sort_func == quick_sort:
            sort_func(arr_copy, 0, len(arr_copy) - 1)
            sorted_arr = arr_copy
        else:
            sort_func(arr_copy)
            sorted_arr = arr_copy
        print(f"{name}: {sorted_arr}")
    print()

    # Timing Experiments
    print("Timing Results (in milliseconds):")
    print("Size\tType\t\tInsertion Sort\tMerge Sort\tQuick Sort")
    print("-" * 70)
    for size in sizes:
        for typ in types:
            dataset = generators[typ](size)
            times = {}
            for name, sort_func in sorts.items():
                time_taken = measure_time(sort_func, dataset)
                times[name] = time_taken
            print(f"{size}\t{typ}\t\t{times['Insertion Sort']:.2f}\t\t{times['Merge Sort']:.2f}\t\t{times['Quick Sort']:.2f}")

    # Stability and Memory Notes (for report)
    print("\nStability and Memory Notes:")
    print("Insertion Sort: Stable, In-place")
    print("Merge Sort: Stable, Out-of-place (uses O(n) extra space)")
    print("Quick Sort: Not stable, In-place")