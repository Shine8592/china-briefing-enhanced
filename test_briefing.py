#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
嘟嘟资讯简报系统测试脚本
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from scripts.briefing_generator import BriefingGenerator


def test_basic_functionality():
    """测试基础功能"""
    print("🧪 测试基础功能...")
    
    generator = BriefingGenerator()
    
    # 测试各尺度
    for scale in ['street', 'community', 'personal', 'national', 'global', 'all']:
        print(f"  测试尺度: {scale}")
        briefing = generator.generate_briefing(scale=scale, include_commentary=True, format='markdown')
        assert briefing is not None
        assert len(briefing) > 0
        print(f"    ✓ 生成成功 ({len(briefing)} 字符)")
    
    print("✅ 基础功能测试通过！\n")


def test_commentary():
    """测试嘟嘟点评"""
    print("🧪 测试嘟嘟点评...")
    
    generator = BriefingGenerator()
    
    # 测试不同尺度的点评
    test_news = {
        'title': '测试新闻',
        'source': '测试源',
        'category': 'test',
    }
    
    for scale in ['street', 'community', 'personal', 'national', 'global']:
        commentary = generator.generate_commentary(test_news, scale)
        assert commentary is not None
        assert len(commentary) > 0
        print(f"  {scale}: {commentary}")
    
    print("✅ 嘟嘟点评测试通过！\n")


def test_format_options():
    """测试输出格式"""
    print("🧪 测试输出格式...")
    
    generator = BriefingGenerator()
    
    # 测试Markdown格式
    md = generator.generate_briefing(scale='all', format='markdown')
    assert '**' in md or '🌸' in md
    print("  ✓ Markdown格式正常")
    
    # 测试文本格式
    txt = generator.generate_briefing(scale='all', format='text')
    assert len(txt) > 0
    print("  ✓ 文本格式正常")
    
    print("✅ 输出格式测试通过！\n")


def test_preferences():
    """测试偏好设置"""
    print("🧪 测试偏好设置...")
    
    # 自定义偏好
    custom_prefs = {
        'price_sensitive': False,
        'quality_focused': True,
        'health_first': True,
        'location': '北京',
        'interests': ['technology', 'health'],
    }
    
    generator = BriefingGenerator(preferences=custom_prefs)
    assert generator.preferences['location'] == '北京'
    print("  ✓ 自定义偏好设置成功")
    
    # 生成简报
    briefing = generator.generate_briefing(scale='personal')
    assert briefing is not None
    print("  ✓ 基于偏好生成简报成功")
    
    print("✅ 偏好设置测试通过！\n")


def test_news_sources():
    """测试新闻源"""
    print("🧪 测试新闻源...")
    
    generator = BriefingGenerator()
    
    # 检查新闻源数量
    assert len(generator.news_sources) > 0
    print(f"  ✓ 新闻源数量: {len(generator.news_sources)}")
    
    # 检查新闻源结构
    for key, source in generator.news_sources.items():
        assert 'name' in source
        assert 'url' in source
        assert 'category' in source
    
    print("  ✓ 新闻源结构正确")
    
    print("✅ 新闻源测试通过！\n")


def main():
    """运行所有测试"""
    print("="*50)
    print("🧪 嘟嘟资讯简报系统测试")
    print("="*50)
    print()
    
    try:
        test_basic_functionality()
        test_commentary()
        test_format_options()
        test_preferences()
        test_news_sources()
        
        print("="*50)
        print("🎉 所有测试通过！")
        print("="*50)
        return 0
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
