#!/usr/bin/env python3
"""
ClawHub Skills数据抓取器 v2

一个简单高效的ClawHub Skills数据抓取工具，将技能信息导出为Excel文件。
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import logging
from typing import List, Dict, Optional
from dataclasses import dataclass
import json
from pathlib import Path


@dataclass
class Skill:
    """技能数据模型"""
    name: str
    description: str
    downloads: int
    url: str
    category: Optional[str] = None
    author: Optional[str] = None


class ClawHubScraper:
    """ClawHub Skills抓取器"""
    
    def __init__(self, base_url: str = "https://clawhub.com"):
        self.base_url = base_url
        self.skills_url = f"{base_url}/skills"
        
        # 设置请求头
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
        }
        
        # 设置日志
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
    
    def fetch_page(self, url: str) -> Optional[str]:
        """获取页面内容"""
        try:
            self.logger.info(f"获取页面: {url}")
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            self.logger.error(f"获取页面失败 {url}: {e}")
            return None
    
    def parse_skills(self, html: str) -> List[Skill]:
        """解析技能数据"""
        if not html:
            return []
        
        soup = BeautifulSoup(html, 'html.parser')
        skills = []
        
        # 尝试多种选择器来查找技能卡片
        selectors = [
            '.skill-card',
            '.skill-item',
            '.card',
            '.item',
            '[class*="skill"]',
            'article',
            'section'
        ]
        
        for selector in selectors:
            cards = soup.select(selector)
            if cards:
                self.logger.info(f"使用选择器 '{selector}' 找到 {len(cards)} 个元素")
                break
        else:
            # 如果没有找到特定选择器，尝试通用查找
            cards = soup.find_all(['div', 'article', 'section'])
            self.logger.info(f"使用通用查找找到 {len(cards)} 个元素")
        
        for card in cards[:20]:  # 限制处理数量
            try:
                skill = self._parse_card(card)
                if skill and skill.name != "未知技能":
                    skills.append(skill)
            except Exception as e:
                self.logger.debug(f"解析卡片失败: {e}")
                continue
        
        return skills
    
    def _parse_card(self, card) -> Optional[Skill]:
        """解析单个技能卡片"""
        # 提取技能名称
        name = self._extract_text(card, ['.skill-name', '.name', 'h3', 'h4', 'h5', 'strong', 'b'])
        if not name or len(name) > 100:  # 过滤过长的文本
            name = "未知技能"
        
        # 提取描述
        description = self._extract_text(card, ['.skill-description', '.description', 'p', 'span'])
        
        # 提取下载量
        downloads_text = self._extract_text(card, ['.downloads', '.installs', '.count', '.stats'])
        downloads = self._parse_downloads(downloads_text)
        
        # 提取URL
        url = self._extract_url(card)
        if url and not url.startswith('http'):
            url = f"{self.base_url}{url}" if url.startswith('/') else f"{self.base_url}/{url}"
        
        # 提取分类和作者
        category = self._extract_text(card, ['.category', '.tag', '.type'])
        author = self._extract_text(card, ['.author', '.creator', '.user'])
        
        return Skill(
            name=name.strip(),
            description=(description or "").strip()[:200],  # 限制描述长度
            downloads=downloads,
            url=url or f"{self.base_url}/skills",
            category=category.strip() if category else None,
            author=author.strip() if author else None
        )
    
    def _extract_text(self, element, selectors: List[str]) -> Optional[str]:
        """从元素中提取文本"""
        for selector in selectors:
            found = element.select_one(selector)
            if found and found.text.strip():
                return found.text.strip()
        return None
    
    def _parse_downloads(self, text: Optional[str]) -> int:
        """从文本中解析下载量"""
        if not text:
            return 0
        
        # 移除逗号，提取数字
        import re
        text = text.replace(',', '').replace('，', '')
        
        # 查找数字
        numbers = re.findall(r'\d+', text)
        if numbers:
            return int(numbers[0])
        
        # 处理K/M后缀
        if 'k' in text.lower() or '千' in text:
            num_text = re.sub(r'[^\d.]', '', text)
            if num_text:
                return int(float(num_text) * 1000)
        
        return 0
    
    def _extract_url(self, element) -> Optional[str]:
        """提取URL"""
        link = element.select_one('a[href]')
        if link and link.get('href'):
            return link.get('href')
        return None
    
    def scrape(self, max_pages: int = 3) -> List[Skill]:
        """抓取多页技能数据"""
        all_skills = []
        
        for page in range(1, max_pages + 1):
            self.logger.info(f"正在抓取第 {page} 页...")
            
            # 构建页面URL
            if page == 1:
                url = self.skills_url
            else:
                url = f"{self.skills_url}?page={page}"
            
            html = self.fetch_page(url)
            if not html:
                self.logger.warning(f"第 {page} 页获取失败")
                break
            
            skills = self.parse_skills(html)
            if not skills:
                self.logger.info(f"第 {page} 页没有找到技能数据")
                break
            
            all_skills.extend(skills)
            self.logger.info(f"第 {page} 页找到 {len(skills)} 个技能")
            
            # 礼貌延迟
            time.sleep(1)
        
        self.logger.info(f"总共抓取到 {len(all_skills)} 个技能")
        return all_skills
    
    def to_dataframe(self, skills: List[Skill]) -> pd.DataFrame:
        """转换为DataFrame"""
        data = []
        for skill in skills:
            data.append({
                '技能名称': skill.name,
                '描述': skill.description,
                '下载量': skill.downloads,
                'URL': skill.url,
                '分类': skill.category or '',
                '作者': skill.author or ''
            })
        
        df = pd.DataFrame(data)
        
        # 按下载量排序
        if not df.empty and '下载量' in df.columns:
            df = df.sort_values('下载量', ascending=False)
        
        return df
    
    def save_excel(self, skills: List[Skill], filename: str = "clawhub_skills.xlsx"):
        """保存为Excel文件"""
        if not skills:
            self.logger.warning("没有数据可保存")
            return False
        
        try:
            df = self.to_dataframe(skills)
            
            # 创建输出目录
            output_path = Path(filename)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # 保存为Excel
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='ClawHub Skills', index=False)
                
                # 自动调整列宽
                worksheet = writer.sheets['ClawHub Skills']
                for column in worksheet.columns:
                    max_length = 0
                    column_letter = column[0].column_letter
                    for cell in column:
                        try:
                            cell_length = len(str(cell.value))
                            if cell_length > max_length:
                                max_length = cell_length
                        except:
                            pass
                    adjusted_width = min(max_length + 2, 50)
                    worksheet.column_dimensions[column_letter].width = adjusted_width
            
            self.logger.info(f"Excel文件已保存: {output_path.absolute()}")
            return True
            
        except Exception as e:
            self.logger.error(f"保存Excel失败: {e}")
            return False
    
    def save_json(self, skills: List[Skill], filename: str = "clawhub_skills.json"):
        """保存为JSON文件"""
        if not skills:
            self.logger.warning("没有数据可保存")
            return False
        
        try:
            data = [skill.__dict__ for skill in skills]
            
            output_path = Path(filename)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            self.logger.info(f"JSON文件已保存: {output_path.absolute()}")
            return True
            
        except Exception as e:
            self.logger.error(f"保存JSON失败: {e}")
            return False
    
    def generate_report(self, skills: List[Skill]) -> Dict:
        """生成数据报告"""
        if not skills:
            return {}
        
        df = self.to_dataframe(skills)
        
        report = {
            'total_skills': len(skills),
            'total_downloads': df['下载量'].sum() if not df.empty else 0,
            'avg_downloads': df['下载量'].mean() if not df.empty else 0,
            'max_downloads': df['下载量'].max() if not df.empty else 0,
            'min_downloads': df['下载量'].min() if not df.empty else 0,
        }
        
        # 分类统计
        if not df.empty and '分类' in df.columns and df['分类'].notna().any():
            category_stats = df['分类'].value_counts().to_dict()
            report['categories'] = category_stats
        
        # 作者统计
        if not df.empty and '作者' in df.columns and df['作者'].notna().any():
            author_stats = df['作者'].value_counts().head(10).to_dict()
            report['top_authors'] = author_stats
        
        # 热门技能
        if not df.empty and '下载量' in df.columns:
            top_skills = df.nlargest(10, '下载量')[['技能名称', '下载量']].to_dict('records')
            report['top_skills'] = top_skills
        
        return report


def main():
    """命令行入口点"""
    import argparse
    
    parser = argparse.ArgumentParser(description='抓取ClawHub Skills数据并导出为Excel')
    parser.add_argument('--output', '-o', default='clawhub_skills.xlsx',
                       help='输出Excel文件名 (默认: clawhub_skills.xlsx)')
    parser.add_argument('--json', '-j', action='store_true',
                       help='同时保存为JSON格式')
    parser.add_argument('--pages', '-p', type=int, default=3,
                       help='抓取页数 (默认: 3)')
    parser.add_argument('--report', '-r', action='store_true',
                       help='显示数据报告')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='显示详细日志')
    
    args = parser.parse_args()
    
    # 设置日志级别
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    print("=" * 50)
    print("ClawHub Skills数据抓取器")
    print("=" * 50)
    
    # 创建抓取器
    scraper = ClawHubScraper()
    
    print(f"开始抓取ClawHub Skills数据 (最多{args.pages}页)...")
    print(f"目标URL: {scraper.skills_url}")
    
    # 抓取数据
    skills = scraper.scrape(max_pages=args.pages)
    
    if not skills:
        print("❌ 没有抓取到任何技能数据")
        print("可能的原因:")
        print("1. 网站结构可能已更改")
        print("2. 网络连接问题")
        print("3. 需要更新选择器")
        return
    
    print(f"✅ 成功抓取 {len(skills)} 个技能")
    
    # 保存为Excel
    if scraper.save_excel(skills, args.output):
        print(f"📊 Excel文件已保存: {args.output}")
    
    # 保存为JSON（可选）
    if args.json:
        json_file = args.output.replace('.xlsx', '.json').replace('.xls', '.json')
        if scraper.save_json(skills, json_file):
            print(f"📝 JSON文件已保存: {json_file}")
    
    # 生成报告（可选）
    if args.report:
        report = scraper.generate_report(skills)
        print("\n📈 数据报告:")
        print(f"   总技能数: {report.get('total_skills', 0)}")
        print(f"   总下载量: {report.get('total_downloads', 0):,}")
        print(f"   平均下载量: {report.get('avg_downloads', 0):.1f}")
        print(f"   最高下载量: {report.get('max_downloads', 0):,}")
        print(f"   最低下载量: {report.get('min_downloads', 0):,}")
        
        if 'top_skills' in report:
            print(f"\n🏆 热门技能Top 5:")
            for i, skill in enumerate(report['top_skills'][:5], 1):
                name = skill['技能名称'][:30] + '...' if len(skill['技能名称']) > 30 else skill['技能名称']
                print(f"   {i:2d}. {name:33} - {skill['下载量']:,} 次下载")
    
    print("\n" + "=" * 50)
    print("🎉 抓取完成!")
    print("=" * 50)


if __name__ == "__main__":
    main()