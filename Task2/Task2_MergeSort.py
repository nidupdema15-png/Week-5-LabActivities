import random
import timeit

def merge_sort(array):
    if len(array) <= 1:
        return array

    mid = len(array) // 2
    left = merge_sort(array[:mid])
    right = merge_sort(array[mid:])

    return merge(left, right)

def merge(left, right):
    merged = []
    left_pointer = 0
    right_pointer = 0

    while left_pointer < len(left) and right_pointer < len(right):
        if left[left_pointer] <= right[right_pointer]:
            merged.append(left[left_pointer])
            left_pointer += 1
        else:
            merged.append(right[right_pointer])
            right_pointer += 1

    merged.extend(left[left_pointer:])
    merged.extend(right[right_pointer:])

    return merged

def insertion_sort(arr):
    for i in range(1, len(arr)):
        current_element = arr[i]
        j = i - 1

        while j >= 0 and current_element < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = current_element

    return arr


sizes = [100, 500, 1000, 2000]

print("Merge Sort vs Insertion Sort Benchmark")
print("--------------------------------------")

for size in sizes:
    test_data = [random.randint(1, 10000) for _ in range(size)]

    merge_time = timeit.timeit(lambda: merge_sort(test_data[:]), number=10)
    insertion_time = timeit.timeit(lambda: insertion_sort(test_data[:]), number=10)

    print(f"\nData size: {size}")
    print(f"Merge Sort time: {merge_time:.6f} seconds")
    print(f"Insertion Sort time: {insertion_time:.6f} seconds")

    if merge_time < insertion_time:
        print("Faster algorithm: Merge Sort")
    else:
        print("Faster algorithm: Insertion Sort")