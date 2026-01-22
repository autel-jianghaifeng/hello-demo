def bubble_sort(arr):
    """Sort an array using bubble sort algorithm."""
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

def demo():
    """Demo the bubble sort algorithm with examples."""
    print("冒泡排序演示 (Bubble Sort Demo)")
    print("=" * 40)
    
    # Example arrays
    arrays = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 1, 4, 2, 8],
        [1, 2, 3, 4, 5],
        [9, 7, 5, 3, 1]
    ]
    
    for i, arr in enumerate(arrays, 1):
        original = arr.copy()
        sorted_arr = bubble_sort(arr)
        print(f"示例 {i}:")
        print(f"  原始数组: {original}")
        print(f"  排序后:   {sorted_arr}")
        print()

if __name__ == "__main__":
    demo()