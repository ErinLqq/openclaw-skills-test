#!/usr/bin/env python3
"""
ClawHub Skills抓取器 v2 测试
"""

import pytest
from unittest.mock import Mock, patch
from pathlib import Path
import tempfile
import pandas as pd

from src.clawhub_scraper_v2 import ClawHubScraper, Skill


class TestSkillDataClass:
    """测试Skill数据类"""
    
    def test_skill_creation(self):
        """测试Skill创建"""
        skill = Skill(
            name="测试技能",
            description="测试描述",
            downloads=100,
            url="https://example.com/skill",
            category="工具",
            author="测试作者"
        )
        
        assert skill.name == "测试技能"
        assert skill.description == "测试描述"
        assert skill.downloads == 100
        assert skill.url == "https://example.com/skill"
        assert skill.category == "工具"
        assert skill.author == "测试作者"
    
    def test_skill_default_values(self):
        """测试Skill默认值"""
        skill = Skill(
            name="技能名称",
            description="描述",
            downloads=50,
            url="https://example.com"
        )
        
        assert skill.name == "技能名称"
        assert skill.description == "描述"
        assert skill.downloads == 50
        assert skill.url == "https://example.com"
        assert skill.category is None
        assert skill.author is None


class TestClawHubScraper:
    """测试ClawHubScraper类"""
    
    def test_init(self):
        """测试初始化"""
        scraper = ClawHubScraper()
        assert scraper.base_url == "https://clawhub.com"
        assert scraper.skills_url == "https://clawhub.com/skills"
        assert 'User-Agent' in scraper.headers
    
    def test_init_custom_url(self):
        """测试自定义URL初始化"""
        scraper = ClawHubScraper(base_url="https://test.com")
        assert scraper.base_url == "https://test.com"
        assert scraper.skills_url == "https://test.com/skills"
    
    @patch('src.clawhub_scraper_v2.requests.get')
    def test_fetch_page_success(self, mock_get):
        """测试成功获取页面"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = "<html>测试页面</html>"
        mock_get.return_value = mock_response
        
        scraper = ClawHubScraper()
        result = scraper.fetch_page("https://example.com")
        
        assert result == "<html>测试页面</html>"
        mock_get.assert_called_once_with(
            "https://example.com",
            headers=scraper.headers,
            timeout=10
        )
    
    @patch('src.clawhub_scraper_v2.requests.get')
    def test_fetch_page_failure(self, mock_get):
        """测试获取页面失败"""
        mock_get.side_effect = Exception("网络错误")
        
        scraper = ClawHubScraper()
        result = scraper.fetch_page("https://example.com")
        
        assert result is None
    
    def test_parse_downloads(self):
        """测试解析下载量"""
        scraper = ClawHubScraper()
        
        test_cases = [
            ("1,234次下载", 1234),
            ("2345下载", 2345),
            ("1000", 1000),
            ("1.5K下载", 1500),
            ("没有数字", 0),
            ("", 0),
            ("abc123def", 123),
            ("1,234,567", 1234567),
        ]
        
        for text, expected in test_cases:
            result = scraper._parse_downloads(text)
            assert result == expected, f"文本 '{text}' 应该解析为 {expected}, 但得到 {result}"
    
    def test_extract_text_found(self):
        """测试提取文本（找到）"""
        from bs4 import BeautifulSoup
        
        html = '<div class="skill-name">Python技能</div>'
        soup = BeautifulSoup(html, 'html.parser')
        element = soup.select_one('div')
        
        scraper = ClawHubScraper()
        result = scraper._extract_text(element, ['.skill-name', '.name'])
        
        assert result == "Python技能"
    
    def test_extract_text_not_found(self):
        """测试提取文本（未找到）"""
        from bs4 import BeautifulSoup
        
        html = '<div>没有目标class</div>'
        soup = BeautifulSoup(html, 'html.parser')
        element = soup.select_one('div')
        
        scraper = ClawHubScraper()
        result = scraper._extract_text(element, ['.not-exist'])
        
        assert result is None
    
    def test_extract_url_found(self):
        """测试提取URL（找到）"""
        from bs4 import BeautifulSoup
        
        html = '<a href="/skills/python">链接</a>'
        soup = BeautifulSoup(html, 'html.parser')
        element = soup.select_one('a')
        
        scraper = ClawHubScraper()
        result = scraper._extract_url(element)
        
        assert result == "/skills/python"
    
    def test_extract_url_not_found(self):
        """测试提取URL（未找到）"""
        from bs4 import BeautifulSoup
        
        html = '<div>没有链接</div>'
        soup = BeautifulSoup(html, 'html.parser')
        element = soup.select_one('div')
        
        scraper = ClawHubScraper()
        result = scraper._extract_url(element)
        
        assert result is None
    
    def test_to_dataframe(self):
        """测试转换为DataFrame"""
        skills = [
            Skill(name="技能1", description="描述1", downloads=100, url="https://example.com/1"),
            Skill(name="技能2", description="描述2", downloads=200, url="https://example.com/2"),
            Skill(name="技能3", description="描述3", downloads=300, url="https://example.com/3"),
        ]
        
        scraper = ClawHubScraper()
        df = scraper.to_dataframe(skills)
        
        assert len(df) == 3
        assert list(df.columns) == ['技能名称', '描述', '下载量', 'URL', '分类', '作者']
        assert df['技能名称'].tolist() == ['技能3', '技能2', '技能1']  # 按下载量排序
        assert df['下载量'].tolist() == [300, 200, 100]
    
    def test_to_dataframe_empty(self):
        """测试转换为DataFrame（空列表）"""
        scraper = ClawHubScraper()
        df = scraper.to_dataframe([])
        
        assert len(df) == 0
        assert list(df.columns) == ['技能名称', '描述', '下载量', 'URL', '分类', '作者']
    
    def test_generate_report(self):
        """测试生成报告"""
        skills = [
            Skill(name="技能1", description="描述1", downloads=100, url="...", category="工具"),
            Skill(name="技能2", description="描述2", downloads=200, url="...", category="开发"),
            Skill(name="技能3", description="描述3", downloads=300, url="...", category="工具"),
        ]
        
        scraper = ClawHubScraper()
        report = scraper.generate_report(skills)
        
        assert report['total_skills'] == 3
        assert report['total_downloads'] == 600
        assert report['avg_downloads'] == 200.0
        assert report['max_downloads'] == 300
        assert report['min_downloads'] == 100
        assert 'categories' in report
        assert report['categories']['工具'] == 2
        assert report['categories']['开发'] == 1
    
    def test_generate_report_empty(self):
        """测试生成报告（空列表）"""
        scraper = ClawHubScraper()
        report = scraper.generate_report([])
        
        assert report == {}


class TestFileOperations:
    """测试文件操作"""
    
    def test_save_excel_success(self):
        """测试成功保存Excel"""
        skills = [
            Skill(name="测试技能", description="测试描述", downloads=100, url="https://example.com"),
        ]
        
        scraper = ClawHubScraper()
        
        with tempfile.NamedTemporaryFile(suffix='.xlsx', delete=False) as tmp:
            tmp_path = tmp.name
        
        try:
            result = scraper.save_excel(skills, tmp_path)
            
            assert result is True
            assert Path(tmp_path).exists()
            
            # 验证文件内容
            df = pd.read_excel(tmp_path)
            assert len(df) == 1
            assert df.iloc[0]['技能名称'] == "测试技能"
            assert df.iloc[0]['下载量'] == 100
            
        finally:
            Path(tmp_path).unlink(missing_ok=True)
    
    def test_save_excel_empty(self):
        """测试保存Excel（空数据）"""
        scraper = ClawHubScraper()
        
        with tempfile.NamedTemporaryFile(suffix='.xlsx', delete=False) as tmp:
            tmp_path = tmp.name
        
        try:
            result = scraper.save_excel([], tmp_path)
            assert result is False
            
        finally:
            Path(tmp_path).unlink(missing_ok=True)
    
    def test_save_json_success(self):
        """测试成功保存JSON"""
        skills = [
            Skill(name="测试技能", description="测试描述", downloads=100, url="https://example.com"),
        ]
        
        scraper = ClawHubScraper()
        
        with tempfile.NamedTemporaryFile(suffix='.json', delete=False, mode='w') as tmp:
            tmp_path = tmp.name
        
        try:
            result = scraper.save_json(skills, tmp_path)
            
            assert result is True
            assert Path(tmp_path).exists()
            
            import json
            with open(tmp_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            assert len(data) == 1
            assert data[0]['name'] == "测试技能"
            assert data[0]['downloads'] == 100
            
        finally:
            Path(tmp_path).unlink(missing_ok=True)


class TestIntegration:
    """集成测试"""
    
    @patch('src.clawhub_scraper_v2.ClawHubScraper.fetch_page')
    def test_scrape_integration(self, mock_fetch):
        """测试集成抓取"""
        # 模拟HTML响应
        html_content = """
        <html>
            <div class="skill-card">
                <h3 class="skill-name">Python开发</h3>
                <p class="skill-description">Python开发技能</p>
                <div class="downloads">1,234次下载</div>
                <a href="/skills/python">查看详情</a>
                <span class="category">开发</span>
                <span class="author">开源社区</span>
            </div>
            <div class="skill-card">
                <h3 class="skill-name">数据分析</h3>
                <p class="skill-description">数据分析技能</p>
                <div class="downloads">2,345下载</div>
                <a href="/skills/data">查看详情</a>
                <span class="category">分析</span>
                <span class="author">数据团队</span>
            </div>
        </html>
        """
        
        mock_fetch.return_value = html_content
        
        scraper = ClawHubScraper()
        skills = scraper.scrape(max_pages=1)
        
        assert len(skills) == 2
        assert skills[0].name == "Python开发"
        assert skills[0].downloads == 1234
        assert skills[0].category == "开发"
        assert skills[1].name == "数据分析"
        assert skills[1].downloads == 2345
        assert skills[1].category == "分析"
    
    def test_end_to_end_with_mock_data(self):
        """使用模拟数据的端到端测试"""
        skills = [
            Skill(name="技能A", description="描述A", downloads=1000, url="https://example.com/a", category="工具"),
            Skill(name="技能B", description="描述B", downloads=2000, url="https://example.com/b", category="开发"),
            Skill(name="技能C", description="描述C", downloads=1500, url="https://example.com/c", category="工具"),
        ]
        
        scraper = ClawHubScraper()
        
        # 测试转换为DataFrame
        df = scraper.to_dataframe(skills)
        assert len(df) == 3
        assert df['下载量'].sum() == 4500
        
        # 测试生成报告
        report = scraper.generate_report(skills)
        assert report['total_skills'] == 3
        assert report['total_downloads'] == 4500
        assert report['categories']['工具'] == 2
        assert report['categories']['开发'] == 1


@pytest.mark.parametrize("input_text,expected", [
    ("1,234次下载", 1234),
    ("2345下载", 2345),
    ("1000", 1000),
    ("1.5K下载", 1500),
    ("没有数字", 0),
    ("", 0),
    ("abc123def", 123),
    ("1,234,567", 1234567),
])
def test_parse_downloads_parametrized(input_text, expected):
    """参数化测试解析下载量"""
    scraper = ClawHubScraper()
    result = scraper._parse_downloads(input_text)
    assert result == expected


def test_main_function_import():
    """测试主函数导入"""
    from src.clawhub_scraper_v2 import main
    # 如果能够导入，测试通过
    assert callable(main)


if __name__ == "__main__":
    """直接运行测试"""
    pytest.main([__file__, "-v", "--tb=short"])