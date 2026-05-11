# Python List Operations

一个完整的Python列表操作示例，包含列表取值、最小值查找等多种实用功能。

## 🚀 功能特性

- ✅ **安全列表取值** - 带边界检查的列表元素获取
- ✅ **多种最小值查找方法** - 4种不同的实现方式
- ✅ **获取最小值及其索引** - 同时返回值和位置
- ✅ **错误处理** - 处理空列表和越界访问
- ✅ **多种数据类型支持** - 数字、字符串、浮点数等
- ✅ **实用示例** - 学生成绩查找等实际应用
- ✅ **完整测试** - 包含丰富的测试用例

## 📁 项目结构

```
python-list-operations/
├── list_operations.py    # 主程序文件
├── README.md             # 项目说明
└── examples/             # 使用示例（可选）
```

## 📖 使用说明

### 基本用法

```python
from list_operations import get_list_value, get_min_value

# 创建测试列表
numbers = [42, 17, 89, 3, 56, 23, 91, 8, 34, 72]

# 安全获取列表元素
value = get_list_value(numbers, 2)  # 获取索引2的值: 89

# 获取最小值
min_value = get_min_value(numbers)  # 3

# 获取最小值及其索引
min_value, min_index = get_min_value_with_index(numbers)  # (3, 3)
```

### 所有可用函数

#### 1. `get_list_value(my_list, index)`
安全获取列表指定索引的值，处理越界情况。

```python
# 正常情况
value = get_list_value([1, 2, 3], 1)  # 2

# 越界情况
value = get_list_value([1, 2, 3], 5)  # None，并打印错误信息
```

#### 2. `get_min_value(my_list)`
获取列表中的最小值。

```python
min_value = get_min_value([5, 2, 8, 1, 9])  # 1
```

#### 3. `get_min_value_with_index(my_list)`
获取列表中的最小值及其索引。

```python
min_value, min_index = get_min_value_with_index([5, 2, 8, 1, 9])  # (1, 3)
```

#### 4. `get_min_value_builtin(my_list)`
使用Python内置`min()`函数获取最小值。

```python
min_value = get_min_value_builtin([5, 2, 8, 1, 9])  # 1
```

#### 5. `get_min_value_sorted(my_list)`
通过排序获取列表中的最小值。

```python
min_value = get_min_value_sorted([5, 2, 8, 1, 9])  # 1
```

### 实用示例

```python
# 示例1：学生成绩查找
students = ["张三", "李四", "王五", "赵六", "钱七"]
scores = [85, 92, 78, 95, 88]

min_score, min_index = get_min_value_with_index(scores)
print(f"最低分: {min_score} 分")
print(f"最低分学生: {students[min_index]}")  # 王五

# 示例2：处理不同类型的数据
numbers = [42, 17, 89, 3, 56]          # 整数
floats = [3.14, 2.71, 1.618, 0.577]    # 浮点数
strings = ["apple", "banana", "cherry"] # 字符串

print(get_min_value(numbers))  # 3
print(get_min_value(floats))   # 0.577
print(get_min_value(strings))  # apple (按字母顺序)
```

## 🧪 运行测试

### 运行示例程序
```bash
python3 list_operations.py
```

### 运行单元测试
```bash
python3 test_list_operations.py
```

### 测试输出示例
```
开始运行列表操作模块测试...
==================================================
测试 get_list_value...
✅ get_list_value 测试通过

测试 get_min_value...
✅ get_min_value 测试通过

测试 get_min_value_with_index...
✅ get_min_value_with_index 测试通过

测试 get_min_custom...
✅ get_min_custom 测试通过

测试 get_min_nested...
✅ get_min_nested 测试通过

测试 find_all_min_indices...
✅ find_all_min_indices 测试通过

测试 get_safe_slice...
✅ get_safe_slice 测试通过

测试边界情况...
✅ 边界情况测试通过

==================================================
🎉 所有测试通过！
```

输出示例：
```
原始列表: [42, 17, 89, 3, 56, 23, 91, 8, 34, 72]
列表长度: 10

=== 列表取值示例 ===
第一个元素 (索引 0): 42
最后一个元素 (索引 9): 72
中间元素 (索引 5): 23
索引 100 超出范围 (列表长度: 10)
无效索引 100 的元素: None

=== 取最小值示例 ===
方法1 - 自定义函数获取的最小值: 3
方法2 - 最小值: 3, 索引: 3
方法3 - 内置函数获取的最小值: 3
方法4 - 排序后获取的最小值: 3

=== 更多示例 ===
列表为空，无法获取最小值
空列表最小值: None
单元素列表 [99] 最小值: 99
负数列表 [-5, -10, -3, -1, -8] 最小值: -10
浮点数列表 [3.14, 2.71, 1.618, 0.577, 1.414] 最小值: 0.577
字符串列表 ['apple', 'banana', 'cherry', 'date', 'elderberry'] '最小值' (按字母顺序): apple

=== 实用示例：找出成绩最低的学生 ===
学生: ['张三', '李四', '王五', '赵六', '钱七']
成绩: [85, 92, 78, 95, 88]
最低分: 78 分
最低分学生: 王五

=== Python内置方法示例 ===
直接索引取值 numbers[2]: 89
直接索引取值 numbers[-1] (最后一个): 72
切片取值 numbers[2:5]: [89, 3, 56]
切片取值 numbers[:3] (前3个): [42, 17, 89]
切片取值 numbers[-3:] (后3个): [8, 34, 72]
直接使用 min(numbers): 3
最小值 3 的索引: 3
```

## 🔧 扩展功能

### 添加自定义比较函数

```python
def get_min_custom(my_list, key_func=None):
    """使用自定义比较函数获取最小值"""
    if not my_list:
        return None
    if key_func:
        return min(my_list, key=key_func)
    return min(my_list)

# 示例：按字符串长度获取最小值
strings = ["apple", "banana", "cherry", "date"]
min_by_length = get_min_custom(strings, key=len)  # "date"
```

### 处理嵌套列表

```python
def get_min_nested(nested_list):
    """获取嵌套列表中的最小值"""
    if not nested_list:
        return None
    flat_list = []
    for sublist in nested_list:
        if isinstance(sublist, list):
            flat_list.extend(sublist)
        else:
            flat_list.append(sublist)
    return min(flat_list) if flat_list else None

# 示例
nested = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
print(get_min_nested(nested))  # 1
```

## 📝 代码质量

- **类型提示**: 使用Python类型注解
- **错误处理**: 完善的异常处理
- **文档字符串**: 详细的函数文档
- **测试覆盖**: 丰富的测试用例
- **代码规范**: 遵循PEP 8规范

## 🤝 贡献指南

1. Fork项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建Pull Request

## 📄 许可证

MIT License

## 📞 联系方式

如有问题或建议，请通过GitHub Issues联系。

---

**版本：1.0.0**
**创建时间：2024年**
**最后更新：2024年**