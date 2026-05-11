#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试列表操作模块
"""

import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from list_operations import (
    get_list_value,
    get_min_value,
    get_min_value_with_index,
    get_min_value_builtin,
    get_min_value_sorted,
    get_min_custom,
    get_min_nested,
    find_all_min_indices,
    get_safe_slice
)


def test_get_list_value():
    """测试列表取值函数"""
    print("测试 get_list_value...")
    
    test_list = [10, 20, 30, 40, 50]
    
    # 测试正常索引
    assert get_list_value(test_list, 0) == 10
    assert get_list_value(test_list, 2) == 30
    assert get_list_value(test_list, -1) == 50
    assert get_list_value(test_list, -2) == 40
    
    # 测试越界索引
    assert get_list_value(test_list, 10) is None
    assert get_list_value(test_list, -10) is None
    
    # 测试空列表
    assert get_list_value([], 0) is None
    
    print("✅ get_list_value 测试通过")


def test_get_min_value():
    """测试获取最小值函数"""
    print("测试 get_min_value...")
    
    # 测试正常列表
    assert get_min_value([5, 2, 8, 1, 9]) == 1
    assert get_min_value([-5, -10, -3, -1]) == -10
    assert get_min_value([3.14, 2.71, 1.618]) == 1.618
    
    # 测试字符串列表
    assert get_min_value(["apple", "banana", "cherry"]) == "apple"
    
    # 测试空列表
    assert get_min_value([]) is None
    
    # 测试单元素列表
    assert get_min_value([42]) == 42
    
    print("✅ get_min_value 测试通过")


def test_get_min_value_with_index():
    """测试获取最小值及其索引"""
    print("测试 get_min_value_with_index...")
    
    test_list = [5, 2, 8, 1, 9, 1]
    min_value, min_index = get_min_value_with_index(test_list)
    
    assert min_value == 1
    assert min_index == 3  # 第一个最小值的索引
    
    # 测试空列表
    min_value, min_index = get_min_value_with_index([])
    assert min_value is None
    assert min_index == -1
    
    print("✅ get_min_value_with_index 测试通过")


def test_get_min_custom():
    """测试自定义比较函数"""
    print("测试 get_min_custom...")
    
    strings = ["apple", "banana", "cherry", "date"]
    
    # 默认比较（字母顺序）
    assert get_min_custom(strings) == "apple"
    
    # 按长度比较
    assert get_min_custom(strings, key=len) == "date"
    
    # 测试空列表
    assert get_min_custom([]) is None
    assert get_min_custom([], key=len) is None
    
    print("✅ get_min_custom 测试通过")


def test_get_min_nested():
    """测试嵌套列表最小值"""
    print("测试 get_min_nested...")
    
    # 测试正常嵌套列表
    assert get_min_nested([[1, 2, 3], [4, 5], [6, 7, 8, 9]]) == 1
    assert get_min_nested([[10, 20], [30], [40, 50, 60]]) == 10
    
    # 测试混合列表
    assert get_min_nested([1, [2, 3], 4, [5, 6]]) == 1
    
    # 测试空列表
    assert get_min_nested([]) is None
    assert get_min_nested([[]]) == None  # 内部空列表
    
    print("✅ get_min_nested 测试通过")


def test_find_all_min_indices():
    """测试查找所有最小值索引"""
    print("测试 find_all_min_indices...")
    
    # 测试有重复最小值
    assert find_all_min_indices([1, 2, 1, 3, 1, 4]) == [0, 2, 4]
    assert find_all_min_indices([5, 5, 5]) == [0, 1, 2]
    
    # 测试唯一最小值
    assert find_all_min_indices([5, 2, 8, 1, 9]) == [3]
    
    # 测试空列表
    assert find_all_min_indices([]) == []
    
    print("✅ find_all_min_indices 测试通过")


def test_get_safe_slice():
    """测试安全切片函数"""
    print("测试 get_safe_slice...")
    
    test_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    # 测试正常切片
    assert get_safe_slice(test_list, 2, 5) == [3, 4, 5]
    
    # 测试越界切片
    assert get_safe_slice(test_list, 2, 20) == [3, 4, 5, 6, 7, 8, 9, 10]
    assert get_safe_slice(test_list, -5, -1) == [6, 7, 8, 9]
    assert get_safe_slice(test_list, -20, 3) == [1, 2, 3]
    
    # 测试反向索引
    assert get_safe_slice(test_list, 5, 2) == [3, 4, 5]
    
    # 测试空列表
    assert get_safe_slice([], 0, 5) == []
    
    print("✅ get_safe_slice 测试通过")


def test_edge_cases():
    """测试边界情况"""
    print("测试边界情况...")
    
    # 测试各种数据类型
    assert get_min_value([1, 2.5, 3]) == 1
    assert get_min_value(["a", "b", "c"]) == "a"
    
    # 测试负索引取值
    test_list = [10, 20, 30, 40, 50]
    assert get_list_value(test_list, -1) == 50
    assert get_list_value(test_list, -len(test_list)) == 10
    
    # 测试只有一个元素的列表
    assert get_min_value_with_index([42]) == (42, 0)
    
    # 测试所有元素相同
    assert find_all_min_indices([7, 7, 7, 7]) == [0, 1, 2, 3]
    
    print("✅ 边界情况测试通过")


def run_all_tests():
    """运行所有测试"""
    print("开始运行列表操作模块测试...")
    print("=" * 50)
    
    try:
        test_get_list_value()
        print()
        
        test_get_min_value()
        print()
        
        test_get_min_value_with_index()
        print()
        
        test_get_min_custom()
        print()
        
        test_get_min_nested()
        print()
        
        test_find_all_min_indices()
        print()
        
        test_get_safe_slice()
        print()
        
        test_edge_cases()
        print()
        
        print("=" * 50)
        print("🎉 所有测试通过！")
        return True
        
    except AssertionError as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    # 运行测试
    success = run_all_tests()
    
    # 运行示例
    if success:
        print("\n运行模块示例...")
        print("=" * 50)
        
        # 导入主模块运行示例
        from list_operations import main as list_ops_main
        list_ops_main()
    
    sys.exit(0 if success else 1)