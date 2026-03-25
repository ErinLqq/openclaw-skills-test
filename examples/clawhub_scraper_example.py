#!/usr/bin/env python3
"""
ClawHub Skills抓取器使用示例

这个示例展示了如何使用clawhub_scraper模块抓取技能数据。
"""

import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from clawhub_scraper import ClawhubScraper


def example_basic_usage():
    """基础使用示例"""
    print("=== ClawHub Skills抓取器基础使用示例 ===\n")
    
    # 创建抓取器实例
    scraper = ClawhubScraper()
    
    print("1. 抓取技能数据...")
    skills = scraper.scrape_all_skills(max_pages=2)
    
    if not skills:
        print("❌ 没有抓取到数据，可能是网站结构变化或网络问题")
        print("   你可以手动检查 https://clawhub.com/skills")
        return
    
    print(f"✅ 成功抓取 {len(skills)} 个技能\n")
    
    # 显示前5个技能
    print("2. 前5个技能信息:")
    for i, skill in enumerate(skills[:5], 1):
        print(f"   {i}. {skill.name}")
        print(f"      描述: {skill.description[:80]}..." if len(skill.description) > 80 else f"      描述: {skill.description}")
        print(f"      下载量: {skill.downloads:,}")
        print(f"      分类: {skill.category or '未分类'}")
        print(f"      作者: {skill.author or '未知'}")
        print()
    
    # 保存为Excel
    print("3. 保存为Excel文件...")
    if scraper.save_to_excel(skills, "clawhub_skills.xlsx"):
        print("   ✅ 数据已保存到: clawhub_skills.xlsx")
    
    # 数据分析
    print("\n4. 数据分析:")
    stats = scraper.analyze_data(skills)
    print(f"   总技能数: {stats.get('total_skills', 0)}")
    print(f"   总下载量: {stats.get('total_downloads', 0):,}")
    print(f"   平均下载量: {stats.get('avg_downloads', 0):.1f}")
    
    if 'top_downloaded_skills' in stats:
        print(f"\n   下载量Top 3:")
        for i, skill in enumerate(stats['top_downloaded_skills'][:3], 1):
            print(f"      {i}. {skill['name'][:30]:30} - {skill['downloads']:,} 次下载")


def example_advanced_usage():
    """高级使用示例"""
    print("\n=== 高级使用示例 ===\n")
    
    # 创建抓取器实例
    scraper = ClawhubScraper()
    
    print("1. 抓取更多页面数据...")
    skills = scraper.scrape_all_skills(max_pages=3)
    
    if not skills:
        print("❌ 没有抓取到数据")
        return
    
    print(f"✅ 成功抓取 {len(skills)} 个技能\n")
    
    # 保存多种格式
    print("2. 保存多种格式:")
    scraper.save_to_excel(skills, "clawhub_skills_advanced.xlsx")
    print("   ✅ Excel格式: clawhub_skills_advanced.xlsx")
    
    scraper.save_to_json(skills, "clawhub_skills_advanced.json")
    print("   ✅ JSON格式: clawhub_skills_advanced.json")
    
    # 详细数据分析
    print("\n3. 详细数据分析:")
    stats = scraper.analyze_data(skills)
    
    print(f"   统计信息:")
    print(f"     - 总技能数: {stats.get('total_skills', 0)}")
    print(f"     - 总下载量: {stats.get('total_downloads', 0):,}")
    print(f"     - 平均下载量: {stats.get('avg_downloads', 0):.1f}")
    print(f"     - 最高下载量: {stats.get('max_downloads', 0):,}")
    print(f"     - 最低下载量: {stats.get('min_downloads', 0):,}")
    
    if 'category_distribution' in stats:
        print(f"\n   分类分布:")
        for category, count in list(stats['category_distribution'].items())[:5]:
            print(f"     - {category}: {count} 个技能")
    
    if 'top_authors' in stats:
        print(f"\n   热门作者:")
        for author, count in list(stats['top_authors'].items())[:5]:
            print(f"     - {author}: {count} 个技能")


def example_command_line():
    """命令行使用示例"""
    print("\n=== 命令行使用示例 ===\n")
    
    print("你可以直接运行clawhub_scraper模块:")
    print("  python -m src.clawhub_scraper --help")
    print()
    print("常用命令:")
    print("  1. 抓取数据并保存为Excel:")
    print("     python -m src.clawhub_scraper --output skills.xlsx")
    print()
    print("  2. 抓取5页数据并分析:")
    print("     python -m src.clawhub_scraper --pages 5 --analyze")
    print()
    print("  3. 同时保存Excel和JSON:")
    print("     python -m src.clawhub_scraper --json")
    print()
    print("  4. 自定义输出文件名:")
    print("     python -m src.clawhub_scraper --output my_skills.xlsx --pages 3")


def main():
    """主函数"""
    print("=" * 60)
    print("ClawHub Skills抓取器使用示例")
    print("=" * 60)
    
    try:
        # 基础使用示例
        example_basic_usage()
        
        # 高级使用示例
        example_advanced_usage()
        
        # 命令行使用示例
        example_command_line()
        
        print("\n" + "=" * 60)
        print("🎉 示例运行完成！")
        print("=" * 60)
        print("\n下一步:")
        print("  1. 运行测试: python -m pytest tests/test_clawhub_scraper.py")
        print("  2. 查看生成的Excel文件")
        print("  3. 根据实际网站结构调整选择器")
        
    except ImportError as e:
        print(f"\n❌ 导入失败: {e}")
        print("请先安装依赖: pip install -r requirements.txt")
    except Exception as e:
        print(f"\n❌ 运行出错: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()