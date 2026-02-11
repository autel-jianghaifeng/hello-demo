"""Quick Sort Algorithm Demo"""


def quicksort(arr):
    """Sort an array using the quick sort algorithm."""
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quicksort(left) + middle + quicksort(right)


if __name__ == "__main__":
    # Demo with sample data
    sample = [64, 34, 25, 12, 22, 11, 90, 5, 77, 30]
    print(f"Original: {sample}")
    print(f"Sorted:   {quicksort(sample)}")
