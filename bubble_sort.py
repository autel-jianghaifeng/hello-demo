"""Bubble Sort Algorithm Demo"""


def bubble_sort(arr: list) -> list:
    """
    Sort a list using the bubble sort algorithm.

    Bubble sort repeatedly steps through the list, compares adjacent elements,
    and swaps them if they are in the wrong order. This process repeats until
    the list is sorted.

    Time complexity: O(n^2)
    Space complexity: O(1)
    """
    n = len(arr)
    arr = arr.copy()  # Don't modify the original list

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # If no swapping occurred in this pass, the list is sorted
        if not swapped:
            break

    return arr


if __name__ == "__main__":
    # Demo with different test cases
    test_cases = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 1, 4, 2, 8],
        [1, 2, 3, 4, 5],  # Already sorted
        [5, 4, 3, 2, 1],  # Reverse sorted
        [],               # Empty list
        [1],              # Single element
    ]

    print("Bubble Sort Demo")
    print("=" * 40)

    for arr in test_cases:
        sorted_arr = bubble_sort(arr)
        print(f"Input:  {arr}")
        print(f"Output: {sorted_arr}")
        print("-" * 40)
