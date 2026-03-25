# OpenClaw Skills Test Project

这是一个用于测试OpenClaw Python开发技能的演示项目。

## 🚀 项目概述

这个项目展示了如何使用OpenClaw的Python开发技能来创建、测试和优化Python代码。

## 📁 项目结构

```
openclaw-skills-test/
├── README.md                   # 项目说明文档
├── requirements.txt            # Python依赖
├── .gitignore                 # Git忽略文件
├── src/                       # 源代码目录
│   ├── example.py             # Python示例代码
│   └── clawhub_scraper.py     # ClawHub技能抓取器 🆕
├── tests/                     # 测试目录
│   ├── test_example.py        # 示例代码测试
│   └── test_clawhub_scraper.py # 抓取器测试 🆕
└── examples/                  # 示例代码
    └── clawhub_scraper_example.py # 抓取器使用示例 🆕
```

## 🔧 已安装的OpenClaw技能

1. **python-executor** - Python代码执行器
2. **python-performance-optimization** - Python性能优化
3. **python-testing-patterns** - Python测试模式
4. **write-coding-standards-from-file** - 代码规范生成
5. **programming-assistant** - 通用编程助手

## 🆕 新增功能：ClawHub Skills数据抓取器

### 功能描述
一个用于抓取ClawHub官网skills数据并生成Excel文档的工具。

### 主要特性
- ✅ 抓取ClawHub技能名称、描述、下载量等信息
- ✅ 支持分页抓取
- ✅ 导出为Excel格式
- ✅ 导出为JSON格式
- ✅ 数据统计分析
- ✅ 完整的单元测试覆盖
- ✅ 详细的错误处理

### 快速开始

#### 安装依赖
```bash
pip install -r requirements.txt
```

#### 基本使用
```bash
# 抓取技能数据并保存为Excel
python -m src.clawhub_scraper --output skills.xlsx

# 抓取3页数据并显示分析结果
python -m src.clawhub_scraper --pages 3 --analyze

# 同时保存Excel和JSON格式
python -m src.clawhub_scraper --json
```

#### 使用示例
```python
from src.clawhub_scraper import ClawhubScraper

# 创建抓取器
scraper = ClawhubScraper()

# 抓取数据
skills = scraper.scrape_all_skills(max_pages=2)

# 保存为Excel
scraper.save_to_excel(skills, "clawhub_skills.xlsx")

# 数据分析
stats = scraper.analyze_data(skills)
print(f"总技能数: {stats['total_skills']}")
print(f"总下载量: {stats['total_downloads']:,}")
```

### 运行示例
```bash
# 运行使用示例
python examples/clawhub_scraper_example.py

# 运行测试
python -m pytest tests/test_clawhub_scraper.py -v
```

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

### 2. ClawHub抓取器示例
```python
from src.clawhub_scraper import ClawhubScraper

# 创建抓取器实例
scraper = ClawhubScraper()

# 抓取技能数据
skills = scraper.scrape_all_skills(max_pages=3)

# 显示统计信息
print(f"抓取到 {len(skills)} 个技能")
for skill in skills[:5]:
    print(f"- {skill.name}: {skill.downloads:,} 次下载")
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
# 运行所有测试
python -m pytest tests/

# 运行特定测试文件
python -m pytest tests/test_clawhub_scraper.py -v

# 运行测试并显示覆盖率
python -m pytest tests/ --cov=src --cov-report=html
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

## 🧪 测试覆盖率

ClawHub抓取器模块包含完整的单元测试：
- ✅ SkillData数据类测试
- ✅ ClawhubScraper初始化测试
- ✅ 页面抓取功能测试
- ✅ 数据解析测试
- ✅ Excel导出测试
- ✅ JSON导出测试
- ✅ 数据分析测试
- ✅ 集成测试
- ✅ 参数化测试

运行测试查看覆盖率：
```bash
python -m pytest tests/test_clawhub_scraper.py --cov=src.clawhub_scraper --cov-report=term-missing
```

## 🔄 工作流程示例

这个项目展示了完整的OpenClaw技能工作流程：

1. **代码生成** - 使用programming-assistant生成爬虫代码
2. **测试编写** - 使用python-testing-patterns创建完整测试套件
3. **代码规范** - 使用write-coding-standards-from-file确保代码质量
4. **性能优化** - 使用python-performance-optimization优化代码
5. **代码执行** - 使用python-executor测试运行
6. **Git操作** - 创建分支、提交、推送
7. **PR创建** - 自动创建Pull Request

## 🤝 贡献指南

1. Fork本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 开启Pull Request

## 📄 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

感谢OpenClaw社区提供的强大技能支持！

---
*最后更新: 2026-03-25*  
*新增: ClawHub Skills数据抓取器功能*