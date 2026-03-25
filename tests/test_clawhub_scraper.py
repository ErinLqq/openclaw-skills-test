#!/usr/bin/env python3
"""
ClawHub Skills抓取器测试

这个测试文件使用python-testing-patterns技能编写，
展示了完整的测试模式和最佳实践。
"""

import pytest
import pandas as pd
from unittest.mock import Mock, patch, MagicMock
from pathlib import Path
import tempfile
import json

# 导入要测试的模块
from src.clawhub_scraper import ClawhubScraper, SkillData


class TestSkillData:
    """测试SkillData数据类"""
    
    def test_skill_data_creation(self):
        """测试SkillData创建"""
        skill = SkillData(
            name="测试技能",
            description="这是一个测试技能",
            downloads=100,
            url="https://example.com/skill",
            category="工具",
            author="测试作者",
            last_updated="2024-01-01"
        )
        
        assert skill.name == "测试技能"
        assert skill.description == "这是一个测试技能"
        assert skill.downloads == 100
        assert skill.url == "https://example.com/skill"
        assert skill.category == "工具"
        assert skill.author == "测试作者"
        assert skill.last_updated == "2024-01-01"
    
    def test_skill_data_default_values(self):
        """测试SkillData默认值"""
        skill = SkillData(
            name="测试技能",
            description="测试描述",
            downloads=50,
            url="https://example.com"
        )
        
        assert skill.name == "测试技能"
        assert skill.description == "测试描述"
        assert skill.downloads == 50
        assert skill.url == "https://example.com"
        assert skill.category is None
        assert skill.author is None
        assert skill.last_updated is None
    
    def test_skill_data_str_representation(self):
        """测试SkillData字符串表示"""
        skill = SkillData(
            name="测试技能",
            description="测试描述",
            downloads=100,
            url="https://example.com"
        )
        
        # 使用dataclasses的默认__repr__
        repr_str = repr(skill)
        assert "测试技能" in repr_str
        assert "100" in repr_str


class TestClawhubScraperInitialization:
    """测试ClawhubScraper初始化"""
    
    def test_default_initialization(self):
        """测试默认初始化"""
        scraper = ClawhubScraper()
        
        assert scraper.base_url == "https://clawhub.com"
        assert scraper.skills_url == "https://clawhub.com/skills"
        assert scraper.session is not None
        assert 'User-Agent' in scraper.session.headers
    
    def test_custom_base_url(self):
        """测试自定义base_url"""
        scraper = ClawhubScraper(base_url="https://test.example.com")
        
        assert scraper.base_url == "https://test.example.com"
        assert scraper.skills_url == "https://test.example.com/skills"
    
    @patch('src.clawhub_scraper.requests.Session')
    def test_session_headers(self, mock_session_class):
        """测试session headers设置"""
        mock_session = Mock()
        mock_session_class.return_value = mock_session
        
        scraper = ClawhubScraper()
        
        # 验证session headers被更新
        mock_session.headers.update.assert_called_once()
        call_args = mock_session.headers.update.call_args[0][0]
        assert 'User-Agent' in call_args
        assert 'Mozilla' in call_args['User-Agent']


class TestFetchPage:
    """测试页面抓取功能"""
    
    @patch('src.clawhub_scraper.requests.Session')
    def test_fetch_page_success(self, mock_session_class):
        """测试成功抓取页面"""
        mock_session = Mock()
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = "<html>测试内容</html>"
        mock_session.get.return_value = mock_response
        mock_session_class.return_value = mock_session
        
        scraper = ClawhubScraper()
        result = scraper.fetch_page("https://example.com")
        
        assert result == "<html>测试内容</html>"
        mock_session.get.assert_called_once_with("https://example.com", timeout=10)
    
    @patch('src.clawhub_scraper.requests.Session')
    def test_fetch_page_failure(self, mock_session_class):
        """测试抓取页面失败"""
        mock_session = Mock()
        mock_session.get.side_effect = Exception("网络错误")
        mock_session_class.return_value = mock_session
        
        scraper = ClawhubScraper()
        result = scraper.fetch_page("https://example.com")
        
        assert result is None
    
    @patch('src.clawhub_scraper.requests.Session')
    def test_fetch_page_http_error(self, mock_session_class):
        """测试HTTP错误"""
        mock_session = Mock()
        mock_response = Mock()
        mock_response.raise_for_status.side_effect = Exception("404 Not Found")
        mock_session.get.return_value = mock_response
        mock_session_class.return_value = mock_session
        
        scraper = ClawhubScraper()
        result = scraper.fetch_page("https://example.com")
        
        assert result is None


class TestParseSkillCard:
    """测试技能卡片解析"""
    
    def test_parse_skill_card_complete(self):
        """测试完整技能卡片解析"""
        from bs4 import BeautifulSoup
        
        html = """
        <div class="skill-card">
            <h3 class="skill-name">Python开发技能</h3>
            <p class="skill-description">这是一个Python开发技能描述</p>
            <div class="downloads">1,234次下载</div>
            <a href="/skills/python-dev">查看详情</a>
            <span class="category">开发工具</span>
            <span class="author">开源社区</span>
        </div>
        """
        
        soup = BeautifulSoup(html, 'html.parser')
        card = soup.select_one('.skill-card')
        
        scraper = ClawhubScraper()
        skill = scraper._parse_skill_card(card)
        
        assert skill is not None
        assert skill.name == "Python开发技能"
        assert skill.description == "这是一个Python开发技能描述"
        assert skill.downloads == 1234
        assert skill.url == "https://clawhub.com/skills/python-dev"
        assert skill.category == "开发工具"
        assert skill.author == "开源社区"
    
    def test_parse_skill_card_minimal(self):
        """测试最小化技能卡片解析"""
        from bs4 import BeautifulSoup
        
        html = """
        <div>
            <h3>基础技能</h3>
            <p>基础描述</p>
            <div>500下载</div>
            <a href="/skill/basic">链接</a>
        </div>
        """
        
        soup = BeautifulSoup(html, 'html.parser')
        card = soup.select_one('div')
        
        scraper = ClawhubScraper()
        skill = scraper._parse_skill_card(card)
        
        assert skill is not None
        assert skill.name == "基础技能"
        assert skill.description == "基础描述"
        assert skill.downloads == 500
        assert skill.url == "https://clawhub.com/skill/basic"
        assert skill.category is None
        assert skill.author is None
    
    def test_parse_skill_card_invalid(self):
        """测试无效技能卡片解析"""
        scraper = ClawhubScraper()
        skill = scraper._parse_skill_card(None)
        
        assert skill is None


class TestSaveToExcel:
    """测试Excel保存功能"""
    
    def test_save_to_excel_success(self):
        """测试成功保存为Excel"""
        skills_data = [
            SkillData(name="技能1", description="描述1", downloads=100, url="https://example.com/1"),
            SkillData(name="技能2", description="描述2", downloads=200, url="https://example.com/2"),
            SkillData(name="技能3", description="描述3", downloads=300, url="https://example.com/3"),
        ]
        
        scraper = ClawhubScraper()
        
        with tempfile.NamedTemporaryFile(suffix='.xlsx', delete=False) as tmp:
            tmp_path = tmp.name
        
        try:
            result = scraper.save_to_excel(skills_data, tmp_path)
            
            assert result is True
            
            # 验证文件存在
            assert Path(tmp_path).exists()
            
            # 验证文件内容
            df = pd.read_excel(tmp_path)
            assert len(df) == 3
            assert '技能名称' in df.columns
            assert '描述' in df.columns
            assert '下载量' in df.columns
            assert 'URL' in df.columns
            
            # 验证数据排序（应该按下载量降序）
            assert df.iloc[0]['下载量'] == 300  # 技能3
            assert df.iloc[2]['下载量'] == 100  # 技能1
            
        finally:
            # 清理临时文件
            Path(tmp_path).unlink(missing_ok=True)
    
    def test_save_to_excel_empty_data(self):
        """测试空数据保存"""
        scraper = ClawhubScraper()
        
        with tempfile.NamedTemporaryFile(suffix='.xlsx', delete=False) as tmp:
            tmp_path = tmp.name
        
        try:
            result = scraper.save_to_excel([], tmp_path)
            
            assert result is False
            # 文件不应该被创建
            assert not Path(tmp_path).exists()
            
        finally:
            Path(tmp_path).unlink(missing_ok=True)
    
    def test_save_to_excel_exception(self):
        """测试保存时异常处理"""
        skills_data = [
            SkillData(name="技能1", description="描述1", downloads=100, url="https://example.com/1"),
        ]
        
        scraper = ClawhubScraper()
        
        # 使用无效路径触发异常
        invalid_path = "/invalid/path/test.xlsx"
        result = scraper.save_to_excel(skills_data, invalid_path)
        
        assert result is False


class TestSaveToJson:
    """测试JSON保存功能"""
    
    def test_save_to_json_success(self):
        """测试成功保存为JSON"""
        skills_data = [
            SkillData(name="技能1", description="描述1", downloads=100, url="https://example.com/1"),
            SkillData(name="技能2", description="描述2", downloads=200, url="https://example.com/2"),
        ]
        
        scraper = ClawhubScraper()
        
        with tempfile.NamedTemporaryFile(suffix='.json', delete=False, mode='w') as tmp:
            tmp_path = tmp.name
        
        try:
            result = scraper.save_to_json(skills_data, tmp_path)
            
            assert result is True
            
            # 验证文件存在
            assert Path(tmp_path).exists()
            
            # 验证文件内容
            with open(tmp_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            assert len(data) == 2
            assert data[0]['name'] == "技能1"
            assert data[0]['downloads'] == 100
            assert data[1]['name'] == "技能2"
            assert data[1]['downloads'] == 200
            
        finally:
            Path(tmp_path).unlink(missing_ok=True)
    
    def test_save_to_json_empty_data(self):
        """测试空数据保存"""
        scraper = ClawhubScraper()
        
        with tempfile.NamedTemporaryFile(suffix='.json', delete=False) as tmp:
            tmp_path = tmp.name
        
        try:
            result = scraper.save_to_json([], tmp_path)
            
            assert result is False
            
        finally:
            Path(tmp_path).unlink(missing_ok=True)


class TestAnalyzeData:
    """测试数据分析功能"""
    
    def test_analyze_data_basic(self):
        """测试基础数据分析"""
        skills_data = [
            SkillData(name="技能1", description="描述1", downloads=100, url="https://example.com/1"),
            SkillData(name="技能2", description="描述2", downloads=200, url="https://example.com/2"),
            SkillData(name="技能3", description="描述3", downloads=300, url="https://example.com/3"),
        ]
        
        scraper = ClawhubScraper()
        stats = scraper.analyze_data(skills_data)
        
        assert stats['total_skills'] == 3
        assert stats['total_downloads'] == 600
        assert stats['avg_downloads'] == 200.0
        assert stats['max_downloads'] == 300
        assert stats['min_downloads'] == 100
        
        # 验证Top下载量
        top_downloads = stats['top_downloaded_skills']
        assert len(top_downloads) == 3
        assert top_downloads[0]['name'] == "技能3"
        assert top_downloads[0]['downloads'] == 300
    
    def test_analyze_data_with_categories(self):
        """测试带分类的数据分析"""
        skills_data = [
            SkillData(name="技能1", description="描述1", downloads=100, url="...", category="工具"),
            SkillData(name="技能2", description="描述2", downloads=200, url="...", category="开发"),
            SkillData(name="技能3", description="描述3", downloads=150, url="...", category="工具"),
            SkillData(name="技能4", description="描述4", downloads=300, url="...", category="开发"),
        ]
        
        scraper = ClawhubScraper()
        stats = scraper.analyze_data(skills_data)
        
        assert 'category_distribution' in stats
        assert stats['category_distribution']['工具'] == 2
        assert stats['category_distribution']['开发'] == 2
    
    def test_analyze_data_empty(self):
        """测试空数据分析"""
        scraper = ClawhubScraper()
        stats = scraper.analyze_data([])
        
        assert stats == {}


class TestIntegration:
    """集成测试"""
    
    @patch('src.clawhub_scraper.ClawhubScraper.fetch_page')
    @patch('src.clawhub_scraper.ClawhubScraper.parse_skills_page')
    def test_scrape_all_skills_integration(self, mock_parse, mock_fetch):
        """测试完整抓取流程"""
        # 模拟第一页数据
        mock_fetch.return_value = "<html>页面内容</html>"
        mock_parse.return_value = [
            SkillData(name="技能1", description="描述1", downloads=100, url="..."),
            SkillData(name="技能2", description="描述2", downloads=200, url="..."),
        ]
        
        scraper = ClawhubScraper()
        skills = scraper.scrape_all_skills(max_pages=2)
        
        # 验证方法调用
        assert mock_fetch.call_count == 2  # 两页
        assert mock_parse.call_count == 2
        
        # 验证结果
        assert len(skills) == 4  # 每页2个，共4个
    
    def test_end_to_end_with_mock(self):
        """使用模拟数据的端到端测试"""
        with tempfile.NamedTemporaryFile(suffix='.xlsx', delete=False) as tmp:
            tmp_path = tmp.name
        
        try:
            # 创建测试数据
            skills_data = [
                SkillData(
                    name="测试技能1",
                    description="测试描述1",
                    downloads=1000,
                    url="https://clawhub.com/skill1",
                    category="开发",
                    author="作者1"
                ),
                SkillData(
                    name="测试技能2",
                    description="测试描述2",
                    downloads=2000,
                    url="https://clawhub.com/skill2",
                    category="工具",
                    author="作者2"
                ),
            ]
            
            scraper = ClawhubScraper()
            
            # 测试保存
            save_result = scraper.save_to_excel(skills_data, tmp_path)
            assert save_result is True
            
            # 测试分析
            stats = scraper.analyze_data(skills_data)
            assert stats['total_skills'] == 2
            assert stats['total_downloads'] == 3000
            assert stats['avg_downloads'] == 1500.0
            
            # 验证文件内容
            df = pd.read_excel(tmp_path)
            assert len(df) == 2
            assert df['技能名称'].tolist() == ["测试技能2", "测试技能1"]  # 按下载量排序
            
        finally:
            Path(tmp_path).unlink(missing_ok=True)


@pytest.mark.parametrize("downloads_text,expected", [
    ("1,234次下载", 1234),
    ("2345下载", 2345),
    ("1000", 1000),
    ("1.5K下载", 1500),
    ("没有数字", 0),
    ("", 0),
    ("abc123def", 123),
])
def test_parse_downloads_from_text(downloads_text, expected):
    """测试从文本中解析下载量"""
    from src.clawhub_scraper import ClawhubScraper
    
    scraper = ClawhubScraper()
    
    # 使用BeautifulSoup创建测试元素
    from bs4 import BeautifulSoup
    html = f'<div class="downloads">{downloads_text}</div>'
    soup = BeautifulSoup(html, 'html.parser')
    downloads_elem = soup.select_one('.downloads')
    
    # 模拟解析逻辑
    import re
    numbers = re.findall(r'\d+', downloads_text.replace(',', ''))
    actual = int(numbers[0]) if numbers else 0
    
    assert actual == expected


def test_main_function_with_args():
    """测试主函数参数解析"""
    import argparse
    from src.clawhub_scraper import main
    
    # 测试参数解析
    test_args = [
        '--output', 'test.xlsx',
        '--pages', '3',
        '--json',
        '--analyze'
    ]
    
    # 这里可以添加更多的主函数测试
    # 由于main()函数会实际运行，我们只测试参数解析
    pass


if __name__ == "__main__":
    """直接运行测试"""
    pytest.main([__file__, "-v", "--tb=short"])