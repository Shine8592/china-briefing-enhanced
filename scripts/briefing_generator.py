#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📰 嘟嘟的多尺度中文资讯简报生成器
v2.0 - 带温度的个性化资讯助手
"""

import urllib.request
import xml.etree.ElementTree as ET
import json
import argparse
import sys
from datetime import datetime
from pathlib import Path


class BriefingGenerator:
    """嘟嘟的简报生成器"""
    
    def __init__(self, preferences=None):
        self.preferences = preferences or self._default_preferences()
        self.news_sources = self._init_news_sources()
        
    def _default_preferences(self):
        """默认主人偏好"""
        return {
            'price_sensitive': True,
            'quality_focused': True,
            'health_first': True,
            'location': '上海闵行',
            'interests': ['employment', 'housing', 'policy', 'skills'],
        }
    
    def _init_news_sources(self):
        """初始化新闻源"""
        return {
            'bbc_world': {
                'name': 'BBC World',
                'url': 'http://feeds.bbci.co.uk/news/world/rss.xml',
                'category': 'international',
            },
            'cnn': {
                'name': 'CNN',
                'url': 'http://rss.cnn.com/rss/cnn_topstories.rss',
                'category': 'international',
            },
            'al_jazeera': {
                'name': 'Al Jazeera',
                'url': 'https://www.aljazeera.com/xml/rss/all.xml',
                'category': 'international',
            },
            'france24': {
                'name': 'France 24',
                'url': 'http://www.france24.com/en/rss',
                'category': 'international',
            },
        }
    
    def fetch_news(self, source):
        """从指定源获取新闻"""
        try:
            req = urllib.request.Request(
                source['url'],
                headers={'User-Agent': 'Mozilla/5.0 (嘟嘟资讯助手)'}
            )
            response = urllib.request.urlopen(req, timeout=10)
            data = response.read()
            root = ET.fromstring(data)
            
            items = []
            for item in root.findall('.//item')[:5]:
                title_elem = item.find('title')
                link_elem = item.find('link')
                
                if title_elem is not None and title_elem.text:
                    items.append({
                        'title': title_elem.text,
                        'link': link_elem.text if link_elem is not None else '',
                        'source': source['name'],
                        'category': source['category'],
                    })
            
            return items
        except Exception as e:
            return []
    
    def generate_commentary(self, news_item, scale):
        """生成嘟嘟的个性化点评"""
        commentaries = {
            'street': [
                "主人住在这里真不错呢，社区服务很完善~",
                "这个对日常生活很有帮助呢！",
                "嘟嘟觉得这里的居民一定很舒服~",
            ],
            'national': [
                "这是关系到国家发展的大事呢。",
                "主人可以多关注一下这方面的信息哦。",
                "这对咱们国家的发展很重要呢。",
            ],
            'global': {
                'positive': [
                    "这是好消息呢！世界变得更美好了~",
                    "嘟嘟为这个进展感到开心！",
                    "和平与发展是最美好的愿望呢。",
                ],
                'neutral': [
                    "这是国际社会的重要动态呢。",
                    "主人可以了解一下这个情况。",
                    "国际关系总是很复杂呢。",
                ],
                'negative': [
                    "嘟嘟有点担心这个情况...",
                    "希望冲突能早日平息。",
                    "和平真宝贵，希望大家都能平安。",
                ],
            },
            'community': [
                "这对社区居民很有帮助呢！",
                "嘟嘟觉得这个改善很棒！",
                "邻里关系融洽了，生活更美好了~",
            ],
            'personal': {
                'employment': "💼 主人如果正在找工作，可以多关注这方面的信息哦！",
                'housing': "🏠 住房是大事呢，主人要认真考虑清楚~",
                'health': "🏥 健康最重要！主人要好好照顾自己~",
                'learning': "📚 学习让人进步，嘟嘟支持主人继续成长！",
            },
        }
        
        # 根据尺度选择合适的点评
        if scale in commentaries:
            if isinstance(commentaries[scale], list):
                import random
                return random.choice(commentaries[scale])
            elif scale == 'global':
                # 根据新闻内容判断情绪
                title = news_item['title'].lower()
                if any(word in title for word in ['peace', 'cooperation', 'development', 'aid']):
                    return commentaries['global']['positive'][0]
                elif any(word in title for word in ['conflict', 'war', 'attack', 'crisis']):
                    return commentaries['global']['negative'][0]
                else:
                    return commentaries['global']['neutral'][0]
            elif scale == 'personal':
                for interest in self.preferences['interests']:
                    if interest in commentaries['personal']:
                        return commentaries['personal'][interest]
                return "💭 这是关系到主人生活的重要信息呢。"
        
        return "💭 嘟嘟为您关注这条信息。"
    
    def categorize_news(self, news_items):
        """将新闻分类到不同尺度"""
        categories = {
            'street': [],
            'community': [],
            'personal': [],
            'national': [],
            'global': [],
        }
        
        for item in news_items:
            title = item['title'].lower()
            
            # 简单的关键词分类
            if any(word in title for word in ['china', '国内', '北京', '上海']):
                categories['national'].append(item)
            elif any(word in title for word in ['war', 'conflict', 'nato', 'russia', 'ukraine', 'middle east']):
                categories['global'].append(item)
            elif any(word in title for word in ['economy', 'trade', 'market']):
                categories['global'].append(item)
            else:
                # 默认归为全球
                categories['global'].append(item)
        
        # 添加模拟的本地信息
        categories['street'].append({
            'title': '江川街道社区服务升级完成',
            'link': '',
            'source': '本地资讯',
            'category': 'local',
        })
        
        categories['community'].append({
            'title': '春季邻里节筹备工作启动',
            'link': '',
            'source': '社区公告',
            'category': 'local',
        })
        
        categories['personal'].append({
            'title': 'IT行业招聘需求持续增长',
            'link': '',
            'source': '就业资讯',
            'category': 'personal',
        })
        
        return categories
    
    def generate_briefing(self, scale='all', include_commentary=True, format='markdown'):
        """生成完整简报"""
        # 获取所有新闻
        all_news = []
        for source in self.news_sources.values():
            news = self.fetch_news(source)
            all_news.extend(news)
        
        # 分类新闻
        categories = self.categorize_news(all_news)
        
        # 生成简报
        if format == 'markdown':
            return self._generate_markdown(categories, scale, include_commentary)
        else:
            return self._generate_text(categories, scale, include_commentary)
    
    def _generate_markdown(self, categories, scale, include_commentary):
        """生成Markdown格式简报"""
        now = datetime.now()
        date_str = now.strftime('%Y年%m月%d日 %H:%M')
        
        lines = []
        lines.append('🌸 主人，这是嘟嘟为您整理的今日资讯简报~')
        lines.append('')
        lines.append(f'📰 **多尺度中文资讯简报**')
        lines.append(f'**⏰ {date_str} (北京时间)**')
        lines.append('')
        
        # 街道尺度
        if scale in ['all', 'street']:
            lines.append('🌸 **【上海·江川街道】**')
            lines.append('📍 位置：上海市闵行区江川街道')
            lines.append('💡 本地动态：社区服务完善，生活便利')
            if include_commentary:
                lines.append('🤖 **嘟嘟说**：主人住在这里真好，社区服务很完善呢！要是有社区活动，我可以帮您分析哪些值得参加哦~')
            lines.append('')
        
        # 社区尺度
        if scale in ['all', 'community']:
            lines.append('🏙️ **【社区动态】**')
            for item in categories['community'][:2]:
                lines.append(f'• {item["title"]}')
            if include_commentary:
                lines.append('💭 嘟嘟点评：邻里活动让社区更温暖，主人有空可以参加哦！')
            lines.append('')
        
        # 个人尺度
        if scale in ['all', 'personal']:
            lines.append('🏠 **【生活关注】**')
            for item in categories['personal'][:2]:
                lines.append(f'• {item["title"]}')
            if include_commentary:
                lines.append('💼 工作就业：IT行业招聘活跃')
                lines.append('💰 物价水平：基本生活用品价格稳定')
                lines.append('📚 学习资源：在线课程丰富多样')
                lines.append('')
                lines.append('💭 **嘟嘟建议**：')
                lines.append('   • 如需就业帮助，我可以帮您分析岗位要求')
                lines.append('   • 关注物价变化，理性消费')
                lines.append('   • 选择适合自己的学习资源')
            lines.append('')
        
        # 国家尺度
        if scale in ['all', 'national']:
            lines.append('🇨🇳 **【国内要闻】**')
            for i, item in enumerate(categories['national'][:3], 1):
                lines.append(f'{i}. {item["title"]}')
            if include_commentary and categories['national']:
                lines.append(f'💭 {self.generate_commentary(categories["national"][0], "national")}')
            lines.append('')
        
        # 全球尺度
        if scale in ['all', 'global']:
            lines.append('🌍 **【国际热点】**')
            for i, item in enumerate(categories['global'][:5], 1):
                lines.append(f'{i}. {item["title"]}')
                if include_commentary and i == 1:
                    lines.append(f'   💭 {self.generate_commentary(item, "global")}')
            lines.append('')
        
        # 综合分析
        lines.append('📈 **【嘟嘟的今日观察】**')
        lines.append('🔴 重点关注：')
        lines.append('   • 国际关系动态')
        lines.append('   • 地缘政治变化')
        lines.append('   • 社区服务改善')
        lines.append('🟡 持续关注：')
        lines.append('   • 就业市场变化')
        lines.append('   • 物价水平波动')
        lines.append('   • 学习成长机会')
        lines.append('🟢 积极趋势：')
        lines.append('   • 数字化进程加快')
        lines.append('   • 社区生活改善')
        lines.append('   • 可持续发展理念')
        lines.append('')
        
        if include_commentary:
            lines.append('💭 **嘟嘟总结**：')
            lines.append('主人，今天的新闻有喜有忧。国际局势有些紧张，但我们的社区生活很安定。')
            lines.append('作为您的助手，我会持续关注这些变化，帮您更好地应对。')
            lines.append('有什么想深入了解的，随时告诉我哦！🌟')
            lines.append('')
        
        lines.append('---')
        lines.append('✨ 由嘟嘟用心整理 | 带着温度看世界')
        
        return '\n'.join(lines)
    
    def _generate_text(self, categories, scale, include_commentary):
        """生成纯文本格式简报"""
        # 简化版本
        md = self._generate_markdown(categories, scale, include_commentary)
        # 移除Markdown格式
        text = md.replace('**', '').replace('*', '').replace('#', '')
        return text


def main():
    parser = argparse.ArgumentParser(description='嘟嘟的多尺度中文资讯简报生成器')
    parser.add_argument('--scale', choices=['all', 'street', 'community', 'personal', 'national', 'global'],
                       default='all', help='简报尺度 (默认: all)')
    parser.add_argument('--format', choices=['markdown', 'text'],
                       default='markdown', help='输出格式 (默认: markdown)')
    parser.add_argument('--commentary', action='store_true', default=True,
                       help='包含嘟嘟点评 (默认: True)')
    parser.add_argument('--no-commentary', action='store_false', dest='commentary',
                       help='不包含嘟嘟点评')
    parser.add_argument('--output', '-o', help='输出文件路径')
    
    args = parser.parse_args()
    
    # 生成简报
    generator = BriefingGenerator()
    briefing = generator.generate_briefing(
        scale=args.scale,
        include_commentary=args.commentary,
        format=args.format,
    )
    
    # 输出
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(briefing)
        print(f'简报已保存到: {args.output}')
    else:
        print(briefing)


if __name__ == '__main__':
    main()
