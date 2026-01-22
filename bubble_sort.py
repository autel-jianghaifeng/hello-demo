def bubble_sort(arr):
    """冒泡排序算法实现"""
    n = len(arr)
    
    # 遍历所有数组元素
    for i in range(n):
        # 标记本轮是否发生交换，用于优化
        swapped = False
        
        # 最后i个元素已经排好序
        for j in range(0, n - i - 1):
            # 如果前一个元素大于后一个元素，交换它们
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # 如果没有发生交换，说明数组已经有序
        if not swapped:
            break
    
    return arr

def demo():
    """演示冒泡排序的使用"""
    # 测试数据
    test_arrays = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 2, 8, 6, 1, 9, 3, 7],
        [1, 2, 3, 4, 5],  # 已排序
        [5, 4, 3, 2, 1],  # 逆序
        [3, 1, 4, 1, 5, 9, 2, 6]
    ]
    
    print("冒泡排序演示")
    print("=" * 40)
    
    for i, arr in enumerate(test_arrays, 1):
        print(f"\n测试 {i}:")
        print(f"原始数组: {arr}")
        
        # 复制数组用于排序
        arr_copy = arr.copy()
        sorted_arr = bubble_sort(arr_copy)
        
        print(f"排序后:   {sorted_arr}")

if __name__ == "__main__":
    demo()