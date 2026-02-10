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


def quicksort_inplace(arr, low=0, high=None):
    """Sort an array in-place using quick sort."""
    if high is None:
        high = len(arr) - 1

    if low < high:
        pivot_index = partition(arr, low, high)
        quicksort_inplace(arr, low, pivot_index - 1)
        quicksort_inplace(arr, pivot_index + 1, high)


def partition(arr, low, high):
    """Partition the array and return the pivot index."""
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


if __name__ == "__main__":
    # Demo with the functional version
    test_data = [64, 34, 25, 12, 22, 11, 90, 5]
    print(f"Original array: {test_data}")
    sorted_arr = quicksort(test_data)
    print(f"Sorted array:   {sorted_arr}")

    # Demo with the in-place version
    test_data2 = [64, 34, 25, 12, 22, 11, 90, 5]
    print(f"\nIn-place sort:")
    print(f"Before: {test_data2}")
    quicksort_inplace(test_data2)
    print(f"After:  {test_data2}")
