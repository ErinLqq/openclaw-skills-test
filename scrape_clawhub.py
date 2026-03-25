#!/usr/bin/env python3
"""
ClawHub Skills数据抓取器 - 最终版本
抓取ClawHub官网skills数据，按下载量排行，生成Excel文档
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import logging
import argparse
from datetime import datetime
from typing import List, Dict, Optional
import sys


def setup_logging():
    """设置日志"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('clawhub_scraper.log')
        ]
    )
    return logging.getLogger(__name__)


class ClawHubScraper:
    """ClawHub Skills抓取器"""
    
    def __init__(self):
        self.base_url = "https://clawhub.com"
        self.skills_url = f"{self.base_url}/skills"
        self.logger = setup_logging()
        
        # 请求头
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
        }
    
    def fetch_page(self, url: str) -> Optional[str]:
        """获取页面内容"""
        try:
            self.logger.info(f"正在获取页面: {url}")
            response = requests.get(url, headers=self.headers, timeout=15)
            response.raise_for_status()
            response.encoding = 'utf-8'
            return response.text
        except requests.RequestException as e:
            self.logger.error(f"获取页面失败 {url}: {e}")
            return None
    
    def extract_skills_from_html(self, html: str) -> List[Dict]:
        """从HTML中提取技能数据"""
        if not html:
            return []
        
        soup = BeautifulSoup(html, 'html.parser')
        skills = []
        
        # 尝试多种可能的HTML结构
        skill_selectors = [
            '.skill-card', '.skill-item', '.card', '.item',
            'article', 'section', 'div[class*="skill"]', 'div[class*="card"]'
        ]
        
        for selector in skill_selectors:
            elements = soup.select(selector)
            if elements:
                self.logger.info(f"使用选择器 '{selector}' 找到 {len(elements)} 个元素")
                for element in elements:
                    skill = self._parse_skill_element(element)
                    if skill and skill.get('name'):
                        skills.append(skill)
                break
        
        # 如果没有找到，尝试更通用的方法
        if not skills:
            self.logger.info("使用通用查找方法")
            all_divs = soup.find_all(['div', 'article', 'section', 'li'])
            for div in all_divs[:50]:  # 限制数量
                skill = self._parse_skill_element(div)
                if skill and skill.get('name'):
                    skills.append(skill)
        
        return skills
    
    def _parse_skill_element(self, element) -> Optional[Dict]:
        """解析单个技能元素"""
        try:
            # 提取名称
            name = self._extract_text(element, [
                'h3', 'h4', 'h5', 'h2', '.skill-name', '.name',
                '.title', '.card-title', '[class*="title"]', '[class*="name"]'
            ])
            
            if not name or len(name) > 100:
                return None
            
            # 提取描述
            description = self._extract_text(element, [
                'p', '.description', '.skill-description', '.desc',
                '[class*="description"]', '[class*="desc"]', '.text'
            ])
            
            # 提取下载量
            downloads_text = self._extract_text(element, [
                '.downloads', '.download-count', '.count', '.stats',
                '.installs', '[class*="download"]', '[class*="count"]'
            ])
            downloads = self._parse_downloads(downloads_text)
            
            # 提取URL
            url = self._extract_url(element)
            if url and not url.startswith('http'):
                url = f"{self.base_url}{url}" if url.startswith('/') else f"{self.base_url}/{url}"
            
            # 提取分类
            category = self._extract_text(element, [
                '.category', '.tag', '.type', '.skill-category',
                '[class*="category"]', '[class*="tag"]'
            ])
            
            # 提取作者
            author = self._extract_text(element, [
                '.author', '.creator', '.user', '.skill-author',
                '[class*="author"]', '[class*="creator"]'
            ])
            
            return {
                'name': name.strip(),
                'description': (description or '').strip()[:300],
                'downloads': downloads,
                'url': url or self.skills_url,
                'category': category.strip() if category else '未分类',
                'author': author.strip() if author else '未知作者'
            }
            
        except Exception as e:
            self.logger.debug(f"解析元素失败: {e}")
            return None
    
    def _extract_text(self, element, selectors: List[str]) -> Optional[str]:
        """从元素中提取文本"""
        for selector in selectors:
            try:
                found = element.select_one(selector)
                if found and found.text.strip():
                    text = found.text.strip()
                    # 清理文本
                    text = ' '.join(text.split())
                    return text
            except:
                continue
        
        # 如果没有找到，尝试直接获取文本
        if element.text.strip():
            text = element.text.strip()
            text = ' '.join(text.split())
            if len(text) < 200:  # 避免获取大段文本
                return text
        
        return None
    
    def _parse_downloads(self, text: Optional[str]) -> int:
        """解析下载量文本为数字"""
        if not text:
            return 0
        
        import re
        
        # 清理文本
        text = text.lower()
        text = text.replace(',', '').replace('，', '')
        
        # 查找数字
        numbers = re.findall(r'[\d.]+', text)
        if not numbers:
            return 0
        
        number_str = numbers[0]
        
        # 处理小数和K/M后缀
        try:
            number = float(number_str)
            
            # 检查后缀
            if 'k' in text or '千' in text:
                number *= 1000
            elif 'm' in text or '百万' in text:
                number *= 1000000
            
            return int(number)
        except:
            return 0
    
    def _extract_url(self, element) -> Optional[str]:
        """提取URL"""
        try:
            # 查找链接
            link = element.select_one('a[href]')
            if link and link.get('href'):
                return link.get('href')
            
            # 查找按钮或其他可点击元素
            for attr in ['href', 'data-href', 'data-url', 'data-link']:
                value = element.get(attr)
                if value:
                    return value
                    
        except:
            pass
        
        return None
    
    def scrape(self, max_pages: int = 5) -> List[Dict]:
        """抓取多页技能数据"""
        all_skills = []
        
        for page in range(1, max_pages + 1):
            self.logger.info(f"正在抓取第 {page}/{max_pages} 页...")
            
            # 构建页面URL
            if page == 1:
                url = self.skills_url
            else:
                url = f"{self.skills_url}?page={page}"
            
            html = self.fetch_page(url)
            if not html:
                self.logger.warning(f"第 {page} 页获取失败，停止抓取")
                break
            
            skills = self.extract_skills_from_html(html)
            if not skills:
                self.logger.info(f"第 {page} 页没有找到技能数据，停止抓取")
                break
            
            all_skills.extend(skills)
            self.logger.info(f"第 {page} 页找到 {len(skills)} 个技能")
            
            # 礼貌延迟，避免被屏蔽
            time.sleep(1.5)
        
        self.logger.info(f"总共抓取到 {len(all_skills)} 个技能")
        return all_skills
    
    def sort_by_downloads(self, skills: List[Dict]) -> List[Dict]:
        """按下载量排序（降序）"""
        return sorted(skills, key=lambda x: x.get('downloads', 0), reverse=True)
    
    def generate_excel(self, skills: List[Dict], filename: str = "clawhub_skills_ranked.xlsx") -> bool:
        """生成Excel文档"""
        if not skills:
            self.logger.warning("没有数据可生成Excel")
            return False
        
        try:
            # 按下载量排序
            sorted_skills = self.sort_by_downloads(skills)
            
            # 创建DataFrame
            df = pd.DataFrame(sorted_skills)
            
            # 重命名列名为中文
            column_mapping = {
                'name': '技能名称',
                'description': '描述',
                'downloads': '下载量',
                'url': '链接',
                'category': '分类',
                'author': '作者'
            }
            df = df.rename(columns=column_mapping)
            
            # 确保列顺序
            columns_order = ['技能名称', '描述', '下载量', '分类', '作者', '链接']
            df = df.reindex(columns=columns_order)
            
            # 添加排名列
            df.insert(0, '排名', range(1, len(df) + 1))
            
            # 创建Excel写入器
            with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                # 写入主要数据
                df.to_excel(writer, sheet_name='Skills Ranking', index=False)
                
                # 创建工作表
                workbook = writer.book
                worksheet = writer.sheets['Skills Ranking']
                
                # 设置列宽
                column_widths = {
                    'A': 8,    # 排名
                    'B': 30,   # 技能名称
                    'C': 50,   # 描述
                    'D': 12,   # 下载量
                    'E': 15,   # 分类
                    'F': 20,   # 作者
                    'G': 40,   # 链接
                }
                
                for col, width in column_widths.items():
                    worksheet.column_dimensions[col].width = width
                
                # 创建统计工作表
                stats_data = {
                    '统计项': ['总技能数', '总下载量', '平均下载量', '最高下载量', '最低下载量'],
                    '数值': [
                        len(df),
                        df['下载量'].sum(),
                        df['下载量'].mean(),
                        df['下载量'].max(),
                        df['下载量'].min()
                    ]
                }
                stats_df = pd.DataFrame(stats_data)
                stats_df.to_excel(writer, sheet_name='Statistics', index=False)
                
                # 创建分类统计
                if '分类' in df.columns:
                    category_stats = df['分类'].value_counts().reset_index()
                    category_stats.columns = ['分类', '技能数量']
                    category_stats.to_excel(writer, sheet_name='Category Stats', index=False)
                
                # 设置统计工作表列宽
                stats_ws = writer.sheets['Statistics']
                stats_ws.column_dimensions['A'].width = 20
                stats_ws.column_dimensions['B'].width = 15
            
            self.logger.info(f"Excel文件已生成: {filename}")
            self.logger.info(f"包含 {len(df)} 个技能数据")
            self.logger.info(f"最高下载量: {df['下载量'].max():,}")
            self.logger.info(f"平均下载量: {df['下载量'].mean():,.1f}")
            
            return True
            
        except Exception as e:
            self.logger.error(f"生成Excel失败: {e}")
            return False
    
    def print_summary(self, skills: List[Dict]):
        """打印数据摘要"""
        if not skills:
            print("没有找到技能数据")
            return
        
        sorted_skills = self.sort_by_downloads(skills)
        
        print("\n" + "="*80)
        print("ClawHub Skills 数据摘要")
        print("="*80)
        print(f"总技能数: {len(sorted_skills)}")
        print(f"总下载量: {sum(s.get('downloads', 0) for s in sorted_skills):,}")
        print(f"平均下载量: {sum(s.get('downloads', 0) for s in sorted_skills) / len(sorted_skills):,.1f}")
        print(f"最高下载量: {max(s.get('downloads', 0) for s in sorted_skills):,}")
        print(f"最低下载量: {min(s.get('downloads', 0) for s in sorted_skills):,}")
        
        # 按分类统计
        categories = {}
        for skill in sorted_skills:
            category = skill.get('category', '未分类')
            categories[category] = categories.get(category, 0) + 1
        
        print(f"\n分类统计:")
        for category, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
            print(f"  {category}: {count} 个技能")
        
        print(f"\nTop 10 热门技能:")
        print("-"*80)
        print(f"{'排名':<4} {'技能名称':<30} {'下载量':>10} {'分类':<15}")
        print("-"*80)
        
        for i, skill in enumerate(sorted_skills[:10], 1):
            name = skill['name'][:28] + '..' if len(skill['name']) > 28 else skill['name']
            downloads = f"{skill['downloads']:,}"
            category = skill.get('category', '未分类')[:13] + '..' if len(skill.get('category', '')) > 13 else skill.get('category', '未分类')
            print(f"{i:<4} {name:<30} {downloads:>10} {category:<15}")
        
        print("="*80)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='抓取ClawHub Skills数据并生成Excel文档')
    parser.add_argument('--output', '-o', default='clawhub_skills_ranked.xlsx',
                       help='输出Excel文件名 (默认: clawhub_skills_ranked.xlsx)')
    parser.add_argument('--pages', '-p', type=int, default=5,
                       help='抓取页数 (默认: 5)')
    parser.add_argument('--summary', '-s', action='store_true',
                       help='显示数据摘要')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='显示详细日志')
    
    args = parser.parse_args()
    
    # 设置日志级别
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    print("\n" + "="*80)
    print("ClawHub Skills 数据抓取器")
    print("="*80)
    print(f"目标网站: https://clawhub.com/skills")
    print(f"输出文件: {args.output}")
    print(f"抓取页数: {args.pages}")
    print("="*80)
    
    # 创建抓取器
    scraper = ClawHubScraper()
    
    # 抓取数据
    print("\n开始抓取数据...")
    skills = scraper.scrape(max_pages=args.pages)
    
    if not skills:
        print("❌ 没有抓取到任何技能数据")
        print("可能的原因:")
        print("1. 网站结构可能已更改")
        print("2. 网络连接问题")
        print("3. 需要更新选择器")
        return
    
    print(f"✅ 成功抓取 {len(skills)} 个技能")
    
    # 生成Excel
    print(f"\n生成Excel文档: {args.output}")
    if scraper.generate_excel(skills, args.output):
        print(f"✅ Excel文件已保存: {args.output}")
        
        # 显示摘要
        if args.summary:
            scraper.print_summary(skills)
        else:
            print(f"\n📊 数据摘要:")
            print(f"   总技能数: {len(skills)}")
            print(f"   总下载量: {sum(s.get('downloads', 0) for s in skills):,}")
            
            sorted_skills = scraper.sort_by_downloads(skills)
            if sorted_skills:
                print(f"   最高下载量: {sorted_skills[0]['downloads']:,} ({sorted_skills[0]['name'][:20]}...)")
                print(f"   使用 --summary 查看完整摘要")
    else:
        print("❌ 生成Excel文件失败")
    
    print("\n" + "="*80)
    print("🎉 抓取完成!")
    print("="*80)


if __name__ == "__main__":
    main()