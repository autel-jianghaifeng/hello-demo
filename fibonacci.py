#!/usr/bin/env python3
"""
斐波那契数列计算器
计算并打印斐波那契数列的前 N 项
"""

def fibonacci(n):
    """
    计算斐波那契数列的前 n 项
    
    Args:
        n (int): 要计算的项数
    
    Returns:
        list: 包含前 n 项斐波那契数的列表
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_value = fib_sequence[i-1] + fib_sequence[i-2]
        fib_sequence.append(next_value)
    
    return fib_sequence


def main():
    """主函数：计算并打印斐波那契数列前10项"""
    n = 10
    result = fibonacci(n)
    
    print(f"斐波那契数列前 {n} 项：")
    print(result)
    
    # 格式化输出
    print("\n详细输出：")
    for idx, value in enumerate(result, start=1):
        print(f"F({idx}) = {value}")


if __name__ == "__main__":
    main()
