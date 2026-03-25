#!/usr/bin/env python3
"""
OpenClaw技能演示测试文件

这个文件展示了如何使用python-testing-patterns技能编写测试。
"""

import pytest
from src.example import fibonacci, quick_sort, find_primes, process_data


class TestFibonacci:
    """测试斐波那契函数"""
    
    def test_fibonacci_base_cases(self):
        """测试基础情况"""
        assert fibonacci(0) == 0
        assert fibonacci(1) == 1
        assert fibonacci(2) == 1
    
    def test_fibonacci_positive_numbers(self):
        """测试正数"""
        assert fibonacci(5) == 5
        assert fibonacci(10) == 55
        assert fibonacci(20) == 6765
    
    def test_fibonacci_negative_numbers(self):
        """测试负数（应该返回0）"""
        assert fibonacci(-1) == 0
        assert fibonacci(-10) == 0
    
    @pytest.mark.parametrize("n,expected", [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (5, 5),
        (6, 8),
        (7, 13),
        (8, 21),
        (9, 34),
        (10, 55),
    ])
    def test_fibonacci_parametrized(self, n, expected):
        """参数化测试"""
        assert fibonacci(n) == expected


class TestQuickSort:
    """测试快速排序函数"""
    
    def test_quick_sort_empty_list(self):
        """测试空列表"""
        assert quick_sort([]) == []
    
    def test_quick_sort_single_element(self):
        """测试单元素列表"""
        assert quick_sort([5]) == [5]
    
    def test_quick_sort_sorted_list(self):
        """测试已排序列表"""
        assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    
    def test_quick_sort_reverse_sorted(self):
        """测试逆序列表"""
        assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    
    def test_quick_sort_duplicates(self):
        """测试包含重复元素的列表"""
        assert quick_sort([3, 1, 4, 1, 5, 9, 2, 6, 5]) == [1, 1, 2, 3, 4, 5, 5, 6, 9]
    
    def test_quick_sort_negative_numbers(self):
        """测试负数"""
        assert quick_sort([-5, -1, -3, -2, -4]) == [-5, -4, -3, -2, -1]


class TestFindPrimes:
    """测试找质数函数"""
    
    def test_find_primes_small_limit(self):
        """测试小范围"""
        assert find_primes(1) == []
        assert find_primes(2) == [2]
        assert find_primes(10) == [2, 3, 5, 7]
    
    def test_find_primes_medium_limit(self):
        """测试中等范围"""
        primes_up_to_20 = [2, 3, 5, 7, 11, 13, 17, 19]
        assert find_primes(20) == primes_up_to_20
    
    def test_find_primes_limit_less_than_2(self):
        """测试小于2的情况"""
        assert find_primes(0) == []
        assert find_primes(1) == []
        assert find_primes(-10) == []
    
    def test_find_primes_first_10_primes(self):
        """测试前10个质数"""
        expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        assert find_primes(30)[:10] == expected


class TestProcessData:
    """测试数据处理函数"""
    
    def test_process_data_empty_list(self):
        """测试空列表"""
        result = process_data([])
        assert result["count"] == 0
        assert result["mean"] == 0
        assert result["median"] == 0
        assert result["min"] == 0
        assert result["max"] == 0
        assert result["sum"] == 0
    
    def test_process_data_single_element(self):
        """测试单元素列表"""
        result = process_data([5.5])
        assert result["count"] == 1
        assert result["mean"] == 5.5
        assert result["median"] == 5.5
        assert result["min"] == 5.5
        assert result["max"] == 5.5
        assert result["sum"] == 5.5
    
    def test_process_data_even_length(self):
        """测试偶数长度列表"""
        data = [1.0, 2.0, 3.0, 4.0]
        result = process_data(data)
        assert result["count"] == 4
        assert result["mean"] == 2.5
        assert result["median"] == 2.5  # (2.0 + 3.0) / 2
        assert result["min"] == 1.0
        assert result["max"] == 4.0
        assert result["sum"] == 10.0
    
    def test_process_data_odd_length(self):
        """测试奇数长度列表"""
        data = [1.0, 2.0, 3.0, 4.0, 5.0]
        result = process_data(data)
        assert result["count"] == 5
        assert result["mean"] == 3.0
        assert result["median"] == 3.0  # 中间值
        assert result["min"] == 1.0
        assert result["max"] == 5.0
        assert result["sum"] == 15.0
    
    def test_process_data_negative_numbers(self):
        """测试负数"""
        data = [-5.0, -3.0, -1.0]
        result = process_data(data)
        assert result["count"] == 3
        assert result["mean"] == -3.0
        assert result["median"] == -3.0
        assert result["min"] == -5.0
        assert result["max"] == -1.0
        assert result["sum"] == -9.0


def test_integration():
    """集成测试：多个函数一起工作"""
    # 生成一些数据
    data = [fibonacci(i) for i in range(1, 11)]
    
    # 对数据进行排序
    sorted_data = quick_sort(data)
    
    # 处理数据
    stats = process_data(sorted_data)
    
    # 验证结果
    assert stats["count"] == 10
    assert stats["min"] == 1
    assert stats["max"] == 55
    assert stats["sum"] == sum(data)


if __name__ == "__main__":
    """直接运行测试"""
    pytest.main([__file__, "-v"])