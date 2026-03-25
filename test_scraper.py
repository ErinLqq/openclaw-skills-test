#!/usr/bin/env python3
"""
测试ClawHub Skills抓取器
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from scrape_clawhub import ClawHubScraper
import tempfile
import pandas as pd


def test_scraper_basic():
    """测试基本功能"""
    print("测试ClawHubScraper基本功能...")
    
    scraper = ClawHubScraper()
    
    # 测试初始化
    assert scraper.base_url == "https://clawhub.com"
    assert scraper.skills_url == "https://clawhub.com/skills"
    print("✅ 初始化测试通过")
    
    # 测试下载量解析
    test_cases = [
        ("1,234次下载", 1234),
        ("2345下载", 2345),
        ("1000", 1000),
        ("1.5K下载", 1500),
        ("2.3k", 2300),
        ("没有数字", 0),
        ("", 0),
        ("abc123def", 123),
        ("1,234,567", 1234567),
    ]
    
    for text, expected in test_cases:
        result = scraper._parse_downloads(text)
        assert result == expected, f"文本 '{text}' 应该解析为 {expected}, 但得到 {result}"
    
    print("✅ 下载量解析测试通过")
    
    # 测试排序功能
    skills = [
        {'name': '技能A', 'downloads': 100},
        {'name': '技能B', 'downloads': 300},
        {'name': '技能C', 'downloads': 200},
    ]
    
    sorted_skills = scraper.sort_by_downloads(skills)
    assert sorted_skills[0]['downloads'] == 300
    assert sorted_skills[1]['downloads'] == 200
    assert sorted_skills[2]['downloads'] == 100
    print("✅ 排序功能测试通过")
    
    # 测试Excel生成（使用模拟数据）
    mock_skills = [
        {'name': 'Python开发', 'description': 'Python开发工具', 'downloads': 1500, 'url': 'https://example.com/1', 'category': '开发', 'author': '开源社区'},
        {'name': '数据分析', 'description': '数据分析工具', 'downloads': 2300, 'url': 'https://example.com/2', 'category': '分析', 'author': '数据团队'},
        {'name': '网页抓取', 'description': '网页抓取工具', 'downloads': 1800, 'url': 'https://example.com/3', 'category': '工具', 'author': '爬虫专家'},
    ]
    
    with tempfile.NamedTemporaryFile(suffix='.xlsx', delete=False) as tmp:
        tmp_path = tmp.name
    
    try:
        result = scraper.generate_excel(mock_skills, tmp_path)
        assert result is True
        assert os.path.exists(tmp_path)
        
        # 验证Excel内容
        df = pd.read_excel(tmp_path, sheet_name='Skills Ranking')
        assert len(df) == 3
        assert '排名' in df.columns
        assert '技能名称' in df.columns
        assert '下载量' in df.columns
        assert df['下载量'].sum() == 5600
        
        print("✅ Excel生成测试通过")
        
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
    
    print("\n" + "="*60)
    print("所有测试通过! 🎉")
    print("="*60)


def test_empty_data():
    """测试空数据处理"""
    print("\n测试空数据处理...")
    
    scraper = ClawHubScraper()
    
    # 测试空列表排序
    empty_sorted = scraper.sort_by_downloads([])
    assert empty_sorted == []
    print("✅ 空列表排序测试通过")
    
    # 测试空数据Excel生成
    with tempfile.NamedTemporaryFile(suffix='.xlsx', delete=False) as tmp:
        tmp_path = tmp.name
    
    try:
        result = scraper.generate_excel([], tmp_path)
        assert result is False
        print("✅ 空数据Excel生成测试通过")
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
    
    print("✅ 空数据处理测试通过")


def run_demo():
    """运行演示"""
    print("\n" + "="*60)
    print("ClawHub Skills抓取器演示")
    print("="*60)
    
    # 创建模拟数据
    mock_skills = [
        {'name': 'Python开发技能', 'description': '用于Python开发的OpenClaw技能', 'downloads': 5200, 'url': 'https://clawhub.com/skills/python', 'category': '开发工具', 'author': '开源社区'},
        {'name': '数据分析技能', 'description': '数据处理和分析工具', 'downloads': 4800, 'url': 'https://clawhub.com/skills/data', 'category': '数据分析', 'author': '数据团队'},
        {'name': '网页抓取技能', 'description': '网页爬虫和数据抓取工具', 'downloads': 3900, 'url': 'https://clawhub.com/skills/web', 'category': '网络工具', 'author': '爬虫专家'},
        {'name': '机器学习技能', 'description': '机器学习模型训练和预测', 'downloads': 3500, 'url': 'https://clawhub.com/skills/ml', 'category': '人工智能', 'author': 'AI实验室'},
        {'name': '自动化测试技能', 'description': '自动化测试框架和工具', 'downloads': 2800, 'url': 'https://clawhub.com/skills/test', 'category': '测试工具', 'author': '质量团队'},
        {'name': '文档处理技能', 'description': '文档解析和处理工具', 'downloads': 2100, 'url': 'https://clawhub.com/skills/doc', 'category': '办公工具', 'author': '文档团队'},
        {'name': '图像处理技能', 'description': '图像识别和处理工具', 'downloads': 1900, 'url': 'https://clawhub.com/skills/image', 'category': '多媒体', 'author': '视觉团队'},
        {'name': 'API集成技能', 'description': 'API调用和集成工具', 'downloads': 1700, 'url': 'https://clawhub.com/skills/api', 'category': '集成工具', 'author': '集成团队'},
        {'name': '数据库技能', 'description': '数据库操作和管理工具', 'downloads': 1500, 'url': 'https://clawhub.com/skills/db', 'category': '数据库', 'author': 'DBA团队'},
        {'name': '安全工具技能', 'description': '安全检测和防护工具', 'downloads': 1200, 'url': 'https://clawhub.com/skills/security', 'category': '安全工具', 'author': '安全团队'},
    ]
    
    scraper = ClawHubScraper()
    
    # 显示摘要
    scraper.print_summary(mock_skills)
    
    # 生成Excel
    output_file = "demo_clawhub_skills.xlsx"
    if scraper.generate_excel(mock_skills, output_file):
        print(f"\n✅ 演示Excel文件已生成: {output_file}")
        print(f"   文件大小: {os.path.getsize(output_file):,} 字节")
        
        # 显示文件内容
        df = pd.read_excel(output_file, sheet_name='Skills Ranking')
        print(f"\n📊 Excel文件内容:")
        print(f"   总行数: {len(df)}")
        print(f"   总列数: {len(df.columns)}")
        print(f"   列名: {', '.join(df.columns.tolist())}")
        
        print(f"\n🏆 Top 5 技能:")
        for i, row in df.head().iterrows():
            print(f"   {int(row['排名'])}. {row['技能名称'][:20]:20} - {row['下载量']:,} 次下载")
    else:
        print("❌ 生成演示Excel文件失败")


def main():
    """主函数"""
    try:
        print("开始测试ClawHub Skills抓取器...")
        
        # 运行基本测试
        test_scraper_basic()
        
        # 运行空数据测试
        test_empty_data()
        
        # 运行演示
        run_demo()
        
        print("\n" + "="*60)
        print("✅ 所有测试和演示完成!")
        print("="*60)
        print("\n使用方式:")
        print("  1. 抓取数据: python scrape_clawhub.py")
        print("  2. 指定输出: python scrape_clawhub.py --output my_skills.xlsx")
        print("  3. 显示摘要: python scrape_clawhub.py --summary")
        print("  4. 详细日志: python scrape_clawhub.py --verbose")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()