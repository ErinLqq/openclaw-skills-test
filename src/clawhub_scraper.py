#!/usr/bin/env python3
"""
ClawHub Skills数据抓取器

这个模块用于抓取ClawHub官网的skills数据，并将结果保存为Excel文件。
功能包括：
1. 抓取skills页面数据
2. 解析技能名称、描述、下载量
3. 保存为Excel文件
4. 提供数据分析和导出功能
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import logging
from typing import List, Dict, Optional
import time
from dataclasses import dataclass
from pathlib import Path
import json


@dataclass
class SkillData:
    """技能数据类"""
    name: str
    description: str
    downloads: int
    url: str
    category: Optional[str] = None
    author: Optional[str] = None
    last_updated: Optional[str] = None


class ClawhubScraper:
    """ClawHub Skills抓取器"""
    
    def __init__(self, base_url: str = "https://clawhub.com"):
        """
        初始化抓取器
        
        参数:
            base_url: ClawHub基础URL
        """
        self.base_url = base_url
        self.skills_url = f"{base_url}/skills"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
        })
        
        # 设置日志
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
    
    def fetch_page(self, url: str) -> Optional[str]:
        """
        获取页面内容
        
        参数:
            url: 要抓取的URL
            
        返回:
            页面HTML内容或None（如果失败）
        """
        try:
            self.logger.info(f"正在抓取: {url}")
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            self.logger.error(f"抓取失败 {url}: {e}")
            return None
    
    def parse_skills_page(self, html: str) -> List[SkillData]:
        """
        解析skills页面，提取技能数据
        
        参数:
            html: 页面HTML内容
            
        返回:
            技能数据列表
        """
        if not html:
            return []
        
        soup = BeautifulSoup(html, 'html.parser')
        skills_data = []
        
        # 根据ClawHub网站结构解析
        # 这里需要根据实际网站结构调整选择器
        skill_cards = soup.select('.skill-card, .skill-item, [class*="skill"]')
        
        if not skill_cards:
            # 如果没有找到特定class，尝试其他选择器
            skill_cards = soup.find_all('div', class_=lambda x: x and 'skill' in x.lower())
        
        self.logger.info(f"找到 {len(skill_cards)} 个技能卡片")
        
        for card in skill_cards:
            try:
                skill = self._parse_skill_card(card)
                if skill:
                    skills_data.append(skill)
            except Exception as e:
                self.logger.warning(f"解析技能卡片失败: {e}")
                continue
        
        return skills_data
    
    def _parse_skill_card(self, card) -> Optional[SkillData]:
        """解析单个技能卡片"""
        try:
            # 技能名称
            name_elem = card.select_one('.skill-name, .name, h3, h4')
            name = name_elem.get_text(strip=True) if name_elem else "未知技能"
            
            # 技能描述
            desc_elem = card.select_one('.skill-description, .description, p')
            description = desc_elem.get_text(strip=True) if desc_elem else ""
            
            # 下载量（需要根据实际网站结构调整）
            downloads = 0
            downloads_elem = card.select_one('.downloads, .installs, .count')
            if downloads_elem:
                downloads_text = downloads_elem.get_text(strip=True)
                # 提取数字
                import re
                numbers = re.findall(r'\d+', downloads_text.replace(',', ''))
                if numbers:
                    downloads = int(numbers[0])
            
            # 技能URL
            url_elem = card.select_one('a[href]')
            url = url_elem['href'] if url_elem else ""
            if url and not url.startswith('http'):
                url = f"{self.base_url}{url}" if url.startswith('/') else f"{self.base_url}/{url}"
            
            # 分类和作者（如果存在）
            category = None
            author = None
            
            category_elem = card.select_one('.category, .tag')
            if category_elem:
                category = category_elem.get_text(strip=True)
            
            author_elem = card.select_one('.author, .creator')
            if author_elem:
                author = author_elem.get_text(strip=True)
            
            return SkillData(
                name=name,
                description=description,
                downloads=downloads,
                url=url,
                category=category,
                author=author
            )
            
        except Exception as e:
            self.logger.error(f"解析技能卡片失败: {e}")
            return None
    
    def scrape_all_skills(self, max_pages: int = 10) -> List[SkillData]:
        """
        抓取所有技能数据（支持分页）
        
        参数:
            max_pages: 最大抓取页数
            
        返回:
            所有技能数据
        """
        all_skills = []
        
        for page in range(1, max_pages + 1):
            self.logger.info(f"正在抓取第 {page} 页")
            
            page_url = f"{self.skills_url}?page={page}" if page > 1 else self.skills_url
            html = self.fetch_page(page_url)
            
            if not html:
                self.logger.warning(f"第 {page} 页抓取失败，停止抓取")
                break
            
            skills = self.parse_skills_page(html)
            if not skills:
                self.logger.info(f"第 {page} 页没有找到技能，可能已到最后一页")
                break
            
            all_skills.extend(skills)
            self.logger.info(f"第 {page} 页找到 {len(skills)} 个技能")
            
            # 避免请求过快
            time.sleep(1)
        
        self.logger.info(f"总共抓取到 {len(all_skills)} 个技能")
        return all_skills
    
    def save_to_excel(self, skills_data: List[SkillData], filename: str = "clawhub_skills.xlsx"):
        """
        将技能数据保存为Excel文件
        
        参数:
            skills_data: 技能数据列表
            filename: 输出文件名
        """
        if not skills_data:
            self.logger.warning("没有数据可保存")
            return False
        
        try:
            # 转换为DataFrame
            data = []
            for skill in skills_data:
                data.append({
                    '技能名称': skill.name,
                    '描述': skill.description,
                    '下载量': skill.downloads,
                    'URL': skill.url,
                    '分类': skill.category or '',
                    '作者': skill.author or '',
                    '最后更新': skill.last_updated or ''
                })
            
            df = pd.DataFrame(data)
            
            # 按下载量排序
            df = df.sort_values('下载量', ascending=False)
            
            # 保存为Excel
            output_path = Path(filename)
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='ClawHub Skills', index=False)
                
                # 获取工作表对象进行格式设置
                worksheet = writer.sheets['ClawHub Skills']
                
                # 设置列宽
                for column in worksheet.columns:
                    max_length = 0
                    column_letter = column[0].column_letter
                    for cell in column:
                        try:
                            if len(str(cell.value)) > max_length:
                                max_length = len(str(cell.value))
                        except:
                            pass
                    adjusted_width = min(max_length + 2, 50)
                    worksheet.column_dimensions[column_letter].width = adjusted_width
            
            self.logger.info(f"数据已保存到: {output_path.absolute()}")
            return True
            
        except Exception as e:
            self.logger.error(f"保存Excel文件失败: {e}")
            return False
    
    def save_to_json(self, skills_data: List[SkillData], filename: str = "clawhub_skills.json"):
        """
        将技能数据保存为JSON文件
        
        参数:
            skills_data: 技能数据列表
            filename: 输出文件名
        """
        if not skills_data:
            self.logger.warning("没有数据可保存")
            return False
        
        try:
            data = [skill.__dict__ for skill in skills_data]
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            self.logger.info(f"数据已保存到: {filename}")
            return True
            
        except Exception as e:
            self.logger.error(f"保存JSON文件失败: {e}")
            return False
    
    def analyze_data(self, skills_data: List[SkillData]):
        """
        分析技能数据并生成统计信息
        
        参数:
            skills_data: 技能数据列表
            
        返回:
            统计信息字典
        """
        if not skills_data:
            return {}
        
        df = pd.DataFrame([skill.__dict__ for skill in skills_data])
        
        stats = {
            'total_skills': len(skills_data),
            'total_downloads': df['downloads'].sum() if 'downloads' in df.columns else 0,
            'avg_downloads': df['downloads'].mean() if 'downloads' in df.columns else 0,
            'max_downloads': df['downloads'].max() if 'downloads' in df.columns else 0,
            'min_downloads': df['downloads'].min() if 'downloads' in df.columns else 0,
        }
        
        # 按分类统计
        if 'category' in df.columns and df['category'].notna().any():
            category_stats = df['category'].value_counts().to_dict()
            stats['category_distribution'] = category_stats
        
        # 按作者统计
        if 'author' in df.columns and df['author'].notna().any():
            author_stats = df['author'].value_counts().head(10).to_dict()
            stats['top_authors'] = author_stats
        
        # 下载量Top 10
        top_downloads = df.nlargest(10, 'downloads')[['name', 'downloads']].to_dict('records')
        stats['top_downloaded_skills'] = top_downloads
        
        return stats


def main():
    """主函数：抓取ClawHub Skills并保存为Excel"""
    import argparse
    
    parser = argparse.ArgumentParser(description='抓取ClawHub Skills数据')
    parser.add_argument('--output', '-o', default='clawhub_skills.xlsx', 
                       help='输出Excel文件名')
    parser.add_argument('--json', '-j', action='store_true',
                       help='同时保存为JSON格式')
    parser.add_argument('--pages', '-p', type=int, default=5,
                       help='最大抓取页数')
    parser.add_argument('--analyze', '-a', action='store_true',
                       help='显示数据分析结果')
    
    args = parser.parse_args()
    
    print("🚀 开始抓取ClawHub Skills数据...")
    
    # 创建抓取器
    scraper = ClawhubScraper()
    
    # 抓取数据
    skills_data = scraper.scrape_all_skills(max_pages=args.pages)
    
    if not skills_data:
        print("❌ 没有抓取到任何技能数据")
        return
    
    print(f"✅ 成功抓取 {len(skills_data)} 个技能")
    
    # 保存为Excel
    if scraper.save_to_excel(skills_data, args.output):
        print(f"📊 数据已保存到: {args.output}")
    
    # 保存为JSON（可选）
    if args.json:
        json_file = args.output.replace('.xlsx', '.json').replace('.xls', '.json')
        if scraper.save_to_json(skills_data, json_file):
            print(f"📝 JSON数据已保存到: {json_file}")
    
    # 数据分析（可选）
    if args.analyze:
        stats = scraper.analyze_data(skills_data)
        print("\n📈 数据分析结果:")
        print(f"   总技能数: {stats.get('total_skills', 0)}")
        print(f"   总下载量: {stats.get('total_downloads', 0):,}")
        print(f"   平均下载量: {stats.get('avg_downloads', 0):.1f}")
        print(f"   最高下载量: {stats.get('max_downloads', 0):,}")
        print(f"   最低下载量: {stats.get('min_downloads', 0):,}")
        
        if 'top_downloaded_skills' in stats:
            print("\n🏆 下载量Top 10:")
            for i, skill in enumerate(stats['top_downloaded_skills'], 1):
                print(f"   {i:2d}. {skill['name'][:40]:40} - {skill['downloads']:,} 次下载")


if __name__ == "__main__":
    main()