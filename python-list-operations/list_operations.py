#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
列表取值和取最小值操作示例
"""

def get_list_value(my_list, index):
    """
    从列表中获取指定索引的值
    
    参数:
        my_list (list): 输入列表
        index (int): 索引位置
        
    返回:
        指定索引的值，如果索引越界则返回None
    """
    if index < 0 or index >= len(my_list):
        print(f"索引 {index} 超出范围 (列表长度: {len(my_list)})")
        return None
    return my_list[index]

def get_min_value(my_list):
    """
    获取列表中的最小值
    
    参数:
        my_list (list): 输入列表
        
    返回:
        列表中的最小值，如果列表为空则返回None
    """
    if not my_list:
        print("列表为空，无法获取最小值")
        return None
    return min(my_list)

def get_min_value_with_index(my_list):
    """
    获取列表中的最小值及其索引
    
    参数:
        my_list (list): 输入列表
        
    返回:
        tuple: (最小值, 索引)，如果列表为空则返回(None, -1)
    """
    if not my_list:
        print("列表为空，无法获取最小值")
        return None, -1
    
    min_value = my_list[0]
    min_index = 0
    
    for i, value in enumerate(my_list):
        if value < min_value:
            min_value = value
            min_index = i
    
    return min_value, min_index

def get_min_value_builtin(my_list):
    """
    使用内置函数获取列表中的最小值
    
    参数:
        my_list (list): 输入列表
        
    返回:
        列表中的最小值，如果列表为空则返回None
    """
    if not my_list:
        print("列表为空，无法获取最小值")
        return None
    return min(my_list)

def get_min_value_sorted(my_list):
    """
    使用排序获取列表中的最小值
    
    参数:
        my_list (list): 输入列表
        
    返回:
        列表中的最小值，如果列表为空则返回None
    """
    if not my_list:
        print("列表为空，无法获取最小值")
        return None
    
    sorted_list = sorted(my_list)
    return sorted_list[0]

def main():
    """主函数，演示各种列表操作"""
    
    # 示例列表
    numbers = [42, 17, 89, 3, 56, 23, 91, 8, 34, 72]
    print("原始列表:", numbers)
    print("列表长度:", len(numbers))
    print()
    
    # 1. 列表取值示例
    print("=== 列表取值示例 ===")
    
    # 获取第一个元素
    first_element = get_list_value(numbers, 0)
    print(f"第一个元素 (索引 0): {first_element}")
    
    # 获取最后一个元素
    last_element = get_list_value(numbers, len(numbers) - 1)
    print(f"最后一个元素 (索引 {len(numbers)-1}): {last_element}")
    
    # 获取中间元素
    middle_index = len(numbers) // 2
    middle_element = get_list_value(numbers, middle_index)
    print(f"中间元素 (索引 {middle_index}): {middle_element}")
    
    # 尝试获取越界元素
    invalid_element = get_list_value(numbers, 100)
    print(f"无效索引 100 的元素: {invalid_element}")
    
    print()
    
    # 2. 取最小值示例
    print("=== 取最小值示例 ===")
    
    # 方法1: 使用自定义函数
    min_value1 = get_min_value(numbers)
    print(f"方法1 - 自定义函数获取的最小值: {min_value1}")
    
    # 方法2: 获取最小值及其索引
    min_value2, min_index2 = get_min_value_with_index(numbers)
    print(f"方法2 - 最小值: {min_value2}, 索引: {min_index2}")
    
    # 方法3: 使用内置函数
    min_value3 = get_min_value_builtin(numbers)
    print(f"方法3 - 内置函数获取的最小值: {min_value3}")
    
    # 方法4: 使用排序
    min_value4 = get_min_value_sorted(numbers)
    print(f"方法4 - 排序后获取的最小值: {min_value4}")
    
    print()
    
    # 3. 更多示例
    print("=== 更多示例 ===")
    
    # 空列表测试
    empty_list = []
    print(f"空列表最小值: {get_min_value(empty_list)}")
    
    # 单个元素列表
    single_list = [99]
    print(f"单元素列表 [99] 最小值: {get_min_value(single_list)}")
    
    # 负数列表
    negative_numbers = [-5, -10, -3, -1, -8]
    print(f"负数列表 {negative_numbers} 最小值: {get_min_value(negative_numbers)}")
    
    # 浮点数列表
    float_numbers = [3.14, 2.71, 1.618, 0.577, 1.414]
    print(f"浮点数列表 {float_numbers} 最小值: {get_min_value(float_numbers)}")
    
    # 字符串列表（按字母顺序）
    strings = ["apple", "banana", "cherry", "date", "elderberry"]
    print(f"字符串列表 {strings} '最小值' (按字母顺序): {get_min_value(strings)}")
    
    print()
    
    # 4. 实用示例：找出成绩最低的学生
    print("=== 实用示例：找出成绩最低的学生 ===")
    
    students = ["张三", "李四", "王五", "赵六", "钱七"]
    scores = [85, 92, 78, 95, 88]
    
    print(f"学生: {students}")
    print(f"成绩: {scores}")
    
    min_score, min_index = get_min_value_with_index(scores)
    print(f"最低分: {min_score} 分")
    print(f"最低分学生: {students[min_index]}")
    
    print()
    
    # 5. 直接使用Python内置方法
    print("=== Python内置方法示例 ===")
    
    # 直接索引取值
    print(f"直接索引取值 numbers[2]: {numbers[2]}")
    print(f"直接索引取值 numbers[-1] (最后一个): {numbers[-1]}")
    
    # 切片取值
    print(f"切片取值 numbers[2:5]: {numbers[2:5]}")
    print(f"切片取值 numbers[:3] (前3个): {numbers[:3]}")
    print(f"切片取值 numbers[-3:] (后3个): {numbers[-3:]}")
    
    # 直接使用min函数
    print(f"直接使用 min(numbers): {min(numbers)}")
    
    # 使用index方法找到最小值的索引
    min_value = min(numbers)
    min_index = numbers.index(min_value)
    print(f"最小值 {min_value} 的索引: {min_index}")

if __name__ == "__main__":
    main()