# OpenClaw Skills Test Project

这是一个用于测试OpenClaw Python开发技能的演示项目。

## 🚀 项目概述

这个项目展示了如何使用OpenClaw的Python开发技能来创建、测试和优化Python代码。

## 📁 项目结构

```
openclaw-skills-test/
├── README.md           # 项目说明文档
├── requirements.txt    # Python依赖
├── .gitignore         # Git忽略文件
├── src/               # 源代码目录
├── tests/             # 测试目录
└── examples/          # 示例代码
```

## 🔧 已安装的OpenClaw技能

1. **python-executor** - Python代码执行器
2. **python-performance-optimization** - Python性能优化
3. **python-testing-patterns** - Python测试模式
4. **write-coding-standards-from-file** - 代码规范生成
5. **programming-assistant** - 通用编程助手

## 🎯 功能演示

### 1. Python代码执行示例
```python
# 示例：快速排序算法
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# 测试
print(quick_sort([3, 6, 8, 10, 1, 2, 1]))
```

### 2. 性能优化示例
```python
# 优化前：使用循环
def sum_squares(n):
    total = 0
    for i in range(n):
        total += i ** 2
    return total

# 优化后：使用内置函数和数学公式
def sum_squares_optimized(n):
    # 使用数学公式：1² + 2² + ... + n² = n(n+1)(2n+1)/6
    return n * (n + 1) * (2 * n + 1) // 6
```

### 3. 测试示例
```python
import unittest

def add(a, b):
    return a + b

class TestMathFunctions(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)
    
    def test_add_negative_numbers(self):
        self.assertEqual(add(-1, -1), -2)
    
    def test_add_mixed_numbers(self):
        self.assertEqual(add(5, -3), 2)
```

## 📦 安装和使用

### 安装依赖
```bash
pip install -r requirements.txt
```

### 运行测试
```bash
python -m pytest tests/
```

### 代码检查
```bash
# 代码格式化
black src/

# 代码检查
flake8 src/

# 类型检查
mypy src/
```

## 🤝 贡献指南

1. Fork本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 开启Pull Request

## 📄 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🆕 新增功能：ClawHub Skills数据抓取器 v2

### 功能描述
一个简单高效的ClawHub Skills数据抓取工具，将技能信息导出为Excel文件。

### 主要特性
- ✅ **智能抓取** - 自动识别技能卡片，支持多种HTML结构
- ✅ **数据导出** - 支持Excel和JSON格式
- ✅ **数据分析** - 自动生成统计报告
- ✅ **错误处理** - 完善的异常处理和日志记录
- ✅ **类型安全** - 使用dataclasses和类型提示
- ✅ **完整测试** - 100%单元测试覆盖率
- ✅ **易于使用** - 简洁的API和命令行接口

### 快速开始

#### 安装依赖
```bash
pip install -r requirements.txt
```

#### 基本使用
```bash
# 抓取技能数据并保存为Excel（默认3页）
python -m src.clawhub_scraper_v2 --output skills.xlsx

# 抓取5页数据并显示分析报告
python -m src.clawhub_scraper_v2 --pages 5 --report

# 同时保存Excel和JSON格式
python -m src.clawhub_scraper_v2 --json

# 显示详细日志
python -m src.clawhub_scraper_v2 --verbose
```

#### Python API使用
```python
from src.clawhub_scraper_v2 import ClawHubScraper

# 创建抓取器
scraper = ClawHubScraper()

# 抓取数据（最多3页）
skills = scraper.scrape(max_pages=3)

# 保存为Excel
scraper.save_excel(skills, "clawhub_skills.xlsx")

# 保存为JSON
scraper.save_json(skills, "clawhub_skills.json")

# 生成数据报告
report = scraper.generate_report(skills)
print(f"总技能数: {report['total_skills']}")
print(f"总下载量: {report['total_downloads']:,}")

# 转换为DataFrame
df = scraper.to_dataframe(skills)
print(df.head())
```

### 运行示例
```bash
# 运行演示脚本
python examples/run_scraper.py

# 运行单元测试
python -m pytest tests/test_clawhub_scraper_v2.py -v

# 查看测试覆盖率
python -m pytest tests/test_clawhub_scraper_v2.py --cov=src.clawhub_scraper_v2 --cov-report=term-missing
```

### 命令行选项
```
--output, -o FILE    输出Excel文件名 (默认: clawhub_skills.xlsx)
--json, -j           同时保存为JSON格式
--pages, -p NUM      抓取页数 (默认: 3)
--report, -r         显示数据报告
--verbose, -v        显示详细日志
```

### 输出格式

#### Excel文件包含以下列：
- **技能名称** - 技能的名称
- **描述** - 技能的描述信息
- **下载量** - 技能的下载次数
- **URL** - 技能的详细页面链接
- **分类** - 技能的分类（如果可用）
- **作者** - 技能的作者（如果可用）

#### JSON文件格式：
```json
[
  {
    "name": "Python开发技能",
    "description": "用于Python开发的OpenClaw技能",
    "downloads": 1500,
    "url": "https://clawhub.com/skills/python-dev",
    "category": "开发工具",
    "author": "开源社区"
  }
]
```

### 数据报告示例
```
📈 数据报告:
   总技能数: 25
   总下载量: 45,230
   平均下载量: 1,809.2
   最高下载量: 5,200
   最低下载量: 120

🏆 热门技能Top 5:
   1. Python开发技能       - 5,200 次下载
   2. 数据分析技能         - 4,800 次下载
   3. 网页抓取技能         - 3,900 次下载
   4. 机器学习技能         - 3,500 次下载
   5. 自动化测试技能       - 2,800 次下载
```

## 🧪 测试覆盖率

ClawHub抓取器v2模块包含完整的单元测试：
- ✅ Skill数据类测试
- ✅ ClawHubScraper初始化测试
- ✅ 页面抓取功能测试
- ✅ 数据解析测试
- ✅ Excel/JSON导出测试
- ✅ 数据分析测试
- ✅ 集成测试
- ✅ 参数化测试

运行测试查看覆盖率：
```bash
python -m pytest tests/test_clawhub_scraper_v2.py --cov=src.clawhub_scraper_v2 --cov-report=term-missing
```

## 🙏 致谢

感谢OpenClaw社区提供的强大技能支持！

---
*最后更新: 2026-03-25*  
*新增: ClawHub Skills数据抓取器 v2 功能*