#!/usr/bin/env python3
"""
ClawHub Skills抓取器使用示例

这个脚本演示了如何使用clawhub_scraper_v2模块。
"""

import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from clawhub_scraper_v2 import ClawHubScraper, Skill


def demo_basic_usage():
    """基础使用演示"""
    print("=" * 60)
    print("ClawHub Skills抓取器 - 基础使用演示")
    print("=" * 60)
    
    # 1. 创建抓取器实例
    print("\n1. 创建抓取器实例...")
    scraper = ClawHubScraper()
    print(f"   基础URL: {scraper.base_url}")
    print(f"   Skills页面: {scraper.skills_url}")
    
    # 2. 创建模拟数据（避免实际网络请求）
    print("\n2. 创建模拟数据...")
    mock_skills = [
        Skill(
            name="Python开发技能",
            description="用于Python开发的OpenClaw技能，包含代码执行、调试等功能",
            downloads=1500,
            url="https://clawhub.com/skills/python-dev",
            category="开发工具",
            author="开源社区"
        ),
        Skill(
            name="数据分析技能",
            description="数据处理和分析工具，支持Pandas、NumPy等库",
            downloads=2300,
            url="https://clawhub.com/skills/data-analysis",
            category="数据分析",
            author="数据团队"
        ),
        Skill(
            name="网页抓取技能",
            description="网页爬虫和数据抓取工具，支持BeautifulSoup、Requests",
            downloads=1800,
            url="https://clawhub.com/skills/web-scraping",
            category="网络工具",
            author="爬虫专家"
        ),
        Skill(
            name="机器学习技能",
            description="机器学习模型训练和预测工具",
            downloads=3200,
            url="https://clawhub.com/skills/ml",
            category="人工智能",
            author="AI实验室"
        ),
        Skill(
            name="自动化测试技能",
            description="自动化测试框架和工具",
            downloads=1200,
            url="https://clawhub.com/skills/testing",
            category="测试工具",
            author="质量团队"
        ),
    ]
    
    print(f"   创建了 {len(mock_skills)} 个模拟技能")
    
    # 3. 转换为DataFrame
    print("\n3. 转换为DataFrame...")
    df = scraper.to_dataframe(mock_skills)
    print(f"   DataFrame形状: {df.shape}")
    print(f"   列名: {', '.join(df.columns.tolist())}")
    
    # 4. 显示数据
    print("\n4. 技能数据预览:")
    print(df[['技能名称', '下载量', '分类']].head())
    
    # 5. 生成报告
    print("\n5. 数据报告:")
    report = scraper.generate_report(mock_skills)
    print(f"   总技能数: {report.get('total_skills', 0)}")
    print(f"   总下载量: {report.get('total_downloads', 0):,}")
    print(f"   平均下载量: {report.get('avg_downloads', 0):.1f}")
    
    if 'categories' in report:
        print(f"\n   分类分布:")
        for category, count in report['categories'].items():
            print(f"     - {category}: {count} 个技能")
    
    if 'top_skills' in report:
        print(f"\n   热门技能Top 3:")
        for i, skill in enumerate(report['top_skills'][:3], 1):
            print(f"     {i}. {skill['技能名称'][:20]:20} - {skill['下载量']:,} 次下载")
    
    return mock_skills, scraper


def demo_file_export(skills, scraper):
    """文件导出演示"""
    print("\n" + "=" * 60)
    print("文件导出演示")
    print("=" * 60)
    
    import tempfile
    import os
    
    # 创建临时目录
    with tempfile.TemporaryDirectory() as tmpdir:
        excel_file = os.path.join(tmpdir, "clawhub_skills_demo.xlsx")
        json_file = os.path.join(tmpdir, "clawhub_skills_demo.json")
        
        # 1. 导出为Excel
        print("\n1. 导出为Excel文件...")
        if scraper.save_excel(skills, excel_file):
            print(f"   ✅ Excel文件已保存: {excel_file}")
            print(f"   文件大小: {os.path.getsize(excel_file):,} 字节")
        
        # 2. 导出为JSON
        print("\n2. 导出为JSON文件...")
        if scraper.save_json(skills, json_file):
            print(f"   ✅ JSON文件已保存: {json_file}")
            print(f"   文件大小: {os.path.getsize(json_file):,} 字节")
        
        # 3. 读取并验证Excel文件
        print("\n3. 验证Excel文件内容...")
        try:
            import pandas as pd
            df_from_file = pd.read_excel(excel_file)
            print(f"   ✅ 成功读取Excel文件")
            print(f"   行数: {len(df_from_file)}")
            print(f"   列数: {len(df_from_file.columns)}")
            print(f"   列名: {', '.join(df_from_file.columns.tolist())}")
        except Exception as e:
            print(f"   ❌ 读取Excel文件失败: {e}")
        
        # 4. 读取并验证JSON文件
        print("\n4. 验证JSON文件内容...")
        try:
            import json
            with open(json_file, 'r', encoding='utf-8') as f:
                json_data = json.load(f)
            print(f"   ✅ 成功读取JSON文件")
            print(f"   技能数量: {len(json_data)}")
            print(f"   第一个技能: {json_data[0]['name']}")
        except Exception as e:
            print(f"   ❌ 读取JSON文件失败: {e}")


def demo_command_line_usage():
    """命令行使用演示"""
    print("\n" + "=" * 60)
    print("命令行使用演示")
    print("=" * 60)
    
    print("\n使用方式:")
    print("  python -m src.clawhub_scraper_v2 [选项]")
    print("\n选项:")
    print("  --output, -o FILE    输出Excel文件名 (默认: clawhub_skills.xlsx)")
    print("  --json, -j           同时保存为JSON格式")
    print("  --pages, -p NUM      抓取页数 (默认: 3)")
    print("  --report, -r         显示数据报告")
    print("  --verbose, -v        显示详细日志")
    print("\n示例:")
    print("  1. 基本使用:")
    print("     python -m src.clawhub_scraper_v2")
    print("\n  2. 指定输出文件:")
    print("     python -m src.clawhub_scraper_v2 --output my_skills.xlsx")
    print("\n  3. 抓取5页并显示报告:")
    print("     python -m src.clawhub_scraper_v2 --pages 5 --report")
    print("\n  4. 同时保存Excel和JSON:")
    print("     python -m src.clawhub_scraper_v2 --json")
    print("\n  5. 显示详细日志:")
    print("     python -m src.clawhub_scraper_v2 --verbose")


def demo_error_handling():
    """错误处理演示"""
    print("\n" + "=" * 60)
    print("错误处理演示")
    print("=" * 60)
    
    scraper = ClawHubScraper()
    
    print("\n1. 空数据处理:")
    empty_df = scraper.to_dataframe([])
    print(f"   空DataFrame形状: {empty_df.shape}")
    
    empty_report = scraper.generate_report([])
    print(f"   空报告: {empty_report}")
    
    print("\n2. 文件保存错误处理:")
    # 尝试保存到无效路径
    invalid_path = "/invalid/path/test.xlsx"
    result = scraper.save_excel([], invalid_path)
    print(f"   无效路径保存结果: {'成功' if result else '失败（预期行为）'}")
    
    print("\n3. 数据验证:")
    # 创建无效数据
    invalid_skill = Skill(
        name="",  # 空名称
        description="测试",
        downloads=-100,  # 负下载量
        url=""
    )
    df = scraper.to_dataframe([invalid_skill])
    print(f"   无效技能处理: {len(df)} 行数据")


def main():
    """主函数"""
    print("🚀 ClawHub Skills抓取器演示")
    print("=" * 60)
    
    try:
        # 演示基础使用
        skills, scraper = demo_basic_usage()
        
        # 演示文件导出
        demo_file_export(skills, scraper)
        
        # 演示命令行使用
        demo_command_line_usage()
        
        # 演示错误处理
        demo_error_handling()
        
        print("\n" + "=" * 60)
        print("🎉 演示完成!")
        print("=" * 60)
        
        print("\n下一步:")
        print("  1. 运行测试: python -m pytest tests/test_clawhub_scraper_v2.py")
        print("  2. 实际抓取: python -m src.clawhub_scraper_v2 --output skills.xlsx")
        print("  3. 查看文档: 阅读README.md获取更多信息")
        
    except ImportError as e:
        print(f"\n❌ 导入失败: {e}")
        print("请安装依赖: pip install requests beautifulsoup4 pandas openpyxl")
    except Exception as e:
        print(f"\n❌ 运行出错: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()