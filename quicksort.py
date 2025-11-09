from typing import List, Any
import random

def partition(arr, low, high, pivot_index):
    pivot = arr[pivot_index]
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    store_index = low
    for i in range(low, high):
        if arr[i] < pivot:
            arr[store_index], arr[i] = arr[i], arr[store_index]
            store_index += 1
    arr[store_index], arr[high] = arr[high], arr[store_index]
    return store_index

def randomized_quicksort(arr: List[Any]) -> List[Any]:
    a = list(arr)
    def helper(a, low, high):
        while low < high:
            pivot_index = random.randint(low, high)
            p = partition(a, low, high, pivot_index)
            if p - 1 - low < high - (p + 1):
                helper(a, low, p - 1)
                low = p + 1
            else:
                helper(a, p + 1, high)
                high = p - 1
    if len(a) > 1:
        helper(a, 0, len(a) - 1)
    return a

def deterministic_quicksort_first_pivot(arr: List[Any]) -> List[Any]:
    a = list(arr)
    def helper(a, low, high):
        while low < high:
            pivot_index = low
            p = partition(a, low, high, pivot_index)
            if p - 1 - low < high - (p + 1):
                helper(a, low, p - 1)
                low = p + 1
            else:
                helper(a, p + 1, high)
                high = p - 1
    if len(a) > 1:
        helper(a, 0, len(a) - 1)
    return a
