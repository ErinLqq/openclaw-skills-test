#!/usr/bin/env python3
"""
OpenClaw技能演示示例

这个文件展示了如何使用OpenClaw的Python开发技能：
1. python-executor - 代码执行
2. python-performance-optimization - 性能优化
3. python-testing-patterns - 测试模式
4. write-coding-standards-from-file - 代码规范
"""

import time
from typing import List, Optional


def fibonacci(n: int) -> int:
    """
    计算第n个斐波那契数
    
    参数:
        n: 斐波那契数列的位置
        
    返回:
        第n个斐波那契数
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    # 使用动态规划优化性能
    fib = [0] * (n + 1)
    fib[1] = 1
    
    for i in range(2, n + 1):
        fib[i] = fib[i - 1] + fib[i - 2]
    
    return fib[n]


def quick_sort(arr: List[int]) -> List[int]:
    """
    快速排序算法实现
    
    参数:
        arr: 要排序的整数列表
        
    返回:
        排序后的列表
    """
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)


def find_primes(limit: int) -> List[int]:
    """
    使用埃拉托斯特尼筛法找出所有小于等于limit的质数
    
    参数:
        limit: 上限值
        
    返回:
        质数列表
    """
    if limit < 2:
        return []
    
    # 初始化标记数组
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    
    # 筛法找质数
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False
    
    return [i for i, prime in enumerate(is_prime) if prime]


def process_data(data: List[float]) -> dict:
    """
    处理数据并返回统计信息
    
    参数:
        data: 浮点数列表
        
    返回:
        包含统计信息的字典
    """
    if not data:
        return {
            "count": 0,
            "mean": 0,
            "median": 0,
            "min": 0,
            "max": 0,
            "sum": 0
        }
    
    sorted_data = sorted(data)
    n = len(data)
    
    # 计算中位数
    if n % 2 == 0:
        median = (sorted_data[n // 2 - 1] + sorted_data[n // 2]) / 2
    else:
        median = sorted_data[n // 2]
    
    return {
        "count": n,
        "mean": sum(data) / n,
        "median": median,
        "min": min(data),
        "max": max(data),
        "sum": sum(data)
    }


def main():
    """主函数，演示各种功能"""
    print("=== OpenClaw Python技能演示 ===\n")
    
    # 1. 斐波那契数列演示
    print("1. 斐波那契数列:")
    for i in range(1, 11):
        print(f"  F({i}) = {fibonacci(i)}")
    
    # 2. 快速排序演示
    print("\n2. 快速排序演示:")
    test_array = [64, 34, 25, 12, 22, 11, 90]
    print(f"  排序前: {test_array}")
    print(f"  排序后: {quick_sort(test_array)}")
    
    # 3. 找质数演示
    print("\n3. 质数查找 (1-50):")
    primes = find_primes(50)
    print(f"  质数: {primes}")
    print(f"  总数: {len(primes)}个")
    
    # 4. 数据处理演示
    print("\n4. 数据处理演示:")
    data = [1.5, 2.3, 3.7, 4.1, 5.8, 6.2, 7.9]
    stats = process_data(data)
    for key, value in stats.items():
        print(f"  {key}: {value:.2f}" if isinstance(value, float) else f"  {key}: {value}")
    
    # 5. 性能测试
    print("\n5. 性能测试:")
    start_time = time.time()
    large_fib = fibonacci(1000)
    fib_time = time.time() - start_time
    print(f"  计算F(1000)用时: {fib_time:.6f}秒")
    
    start_time = time.time()
    large_primes = find_primes(10000)
    prime_time = time.time() - start_time
    print(f"  查找10000以内质数用时: {prime_time:.6f}秒")
    print(f"  找到质数数量: {len(large_primes)}个")


if __name__ == "__main__":
    main()