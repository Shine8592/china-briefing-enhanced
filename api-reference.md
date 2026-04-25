# 📰 升级版资讯简报 API 参考

## 概述

嘟嘟的多尺度中文资讯简报系统 v2.0 提供完整的API接口，支持个性化定制和自动化集成。

## 核心接口

### 1. 生成简报

#### Python API

```python
from skills.china_briefing_enhanced.scripts.briefing_generator import BriefingGenerator

# 创建生成器实例
generator = BriefingGenerator(preferences={
    'price_sensitive': True,
    'quality_focused': True,
    'health_first': True,
    'location': '上海闵行'
})

# 生成完整简报
briefing = generator.generate_briefing(
    scale='all',              # all | street | community | personal | national | global
    include_commentary=True,  # 是否包含嘟嘟点评
    format='markdown'         # markdown | text
)

print(briefing)
```

#### 命令行 API

```bash
# 生成完整简报
python3 briefing_generator.py --scale all --format markdown --commentary

# 生成街道尺度简报
python3 briefing_generator.py --scale street --output street_briefing.md

# 生成纯文本简报（不含嘟嘟点评）
python3 briefing_generator.py --scale global --format text --no-commentary
```

### 2. 参数说明

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `scale` | str | `'all'` | 简报尺度 |
| `format` | str | `'markdown'` | 输出格式 |
| `include_commentary` | bool | `True` | 是否包含点评 |
| `output` | str | `None` | 输出文件路径 |

**scale 可选值：**
- `'all'` - 7个尺度全覆盖
- `'street'` - 街道尺度（本地社区）
- `'community'` - 社区尺度（便民服务）
- `'personal'` - 个人尺度（生活关注）
- `'national'` - 国家尺度（国内要闻）
- `'global'` - 全球尺度（国际热点）

**format 可选值：**
- `'markdown'` - Markdown格式（推荐）
- `'text'` - 纯文本格式

### 3. 配置 API

#### 加载自定义配置

```python
import json
from skills.china_briefing_enhanced.scripts.briefing_generator import BriefingGenerator

# 从文件加载配置
with open('config.json', 'r', encoding='utf-8') as f:
    config = json.load(f)

generator = BriefingGenerator(preferences=config['preferences'])
```

#### 动态更新配置

```python
generator = BriefingGenerator()

# 更新偏好设置
generator.preferences.update({
    'price_sensitive': False,
    'interests': ['technology', 'health']
})

# 更新新闻源
generator.news_sources['custom_source'] = {
    'name': '自定义新闻源',
    'url': 'https://example.com/rss',
    'category': 'international',
}
```

### 4. 新闻源管理

#### 获取可用新闻源

```python
generator = BriefingGenerator()

for key, source in generator.news_sources.items():
    print(f"{key}: {source['name']} - {source['category']}")
```

#### 添加新闻源

```python
generator.news_sources['my_source'] = {
    'name': '我的新闻源',
    'url': 'https://example.com/rss.xml',
    'category': 'national',  # local | national | international | finance | social
    'priority': 2,  # 1-5, 数字越小优先级越高
}
```

#### 移除新闻源

```python
if 'my_source' in generator.news_sources:
    del generator.news_sources['my_source']
```

### 5. 个性化点评 API

#### 生成特定点评

```python
from skills.china_briefing_enhanced.scripts.briefing_generator import BriefingGenerator

generator = BriefingGenerator()

# 为新闻生成点评
news_item = {
    'title': '科技创新推动经济发展',
    'source': '新华社',
    'category': 'national'
}

commentary = generator.generate_commentary(news_item, 'national')
print(commentary)
```

#### 自定义点评模板

```python
generator = BriefingGenerator()

# 添加自定义点评
generator.commentary_templates['custom_scale'] = [
    "这是非常重要的信息！",
    "主人需要特别关注这个。",
    "嘟嘟强烈推荐您了解。",
]

# 使用自定义点评
commentary = generator.generate_commentary(
    news_item, 
    'custom_scale',
    custom_templates=generator.commentary_templates['custom_scale']
)
```

## 响应格式

### Markdown格式示例

```markdown
🌸 主人，这是嘟嘟为您整理的今日资讯简报~

📰 **多尺度中文资讯简报**
**⏰ 2026-04-25 17:13 (北京时间)**

🌸 **【上海·江川街道】**
📍 位置：上海市闵行区江川街道
💡 本地动态：社区服务完善，生活便利
🤖 **嘟嘟说**：主人住在这里真好...

...
```

### 文本格式示例

```
多尺度中文资讯简报
2026-04-25 17:13 (北京时间)

上海·江川街道
位置：上海市闵行区江川街道
本地动态：社区服务完善，生活便利

...
```

## 错误处理

### 常见错误码

| 错误码 | 说明 | 解决方案 |
|--------|------|----------|
| 404 | 新闻源不可用 | 检查URL或切换备用源 |
| 503 | 服务暂时不可用 | 稍后重试 |
| 500 | 服务器错误 | 联系支持 |
| 400 | 参数错误 | 检查参数格式 |

### 错误处理示例

```python
try:
    briefing = generator.generate_briefing(scale='all')
except Exception as e:
    print(f"生成简报失败: {e}")
    # 使用缓存数据或默认内容
    briefing = generator.get_cached_briefing()
```

## 性能优化

### 批量获取新闻

```python
import concurrent.futures

def fetch_batch(sources):
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        results = executor.map(generator.fetch_news, sources)
    return list(results)

# 批量获取
all_news = fetch_batch(list(generator.news_sources.values()))
```

### 缓存机制

```python
import pickle
from datetime import datetime, timedelta

# 保存缓存
with open('briefing_cache.pkl', 'wb') as f:
    cache_data = {
        'briefing': briefing,
        'timestamp': datetime.now(),
    }
    pickle.dump(cache_data, f)

# 加载缓存（如果在1小时内）
with open('briefing_cache.pkl', 'rb') as f:
    cache_data = pickle.load(f)
    if datetime.now() - cache_data['timestamp'] < timedelta(hours=1):
        briefing = cache_data['briefing']
```

## 集成示例

### 与定时任务集成

```python
import schedule
import time
from skills.china_briefing_enhanced.scripts.briefing_generator import BriefingGenerator

generator = BriefingGenerator()

def send_morning_briefing():
    briefing = generator.generate_briefing(scale='all')
    # 发送到QQ、邮件等
    send_to_qq(briefing)

schedule.every().day.at("08:00").do(send_morning_briefing)

while True:
    schedule.run_pending()
    time.sleep(60)
```

### 与Web应用集成

```python
from flask import Flask, jsonify
from skills.china_briefing_enhanced.scripts.briefing_generator import BriefingGenerator

app = Flask(__name__)
generator = BriefingGenerator()

@app.route('/api/briefing')
def get_briefing():
    scale = request.args.get('scale', 'all')
    format = request.args.get('format', 'markdown')
    
    briefing = generator.generate_briefing(
        scale=scale,
        format=format
    )
    
    return jsonify({
        'status': 'success',
        'briefing': briefing,
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    app.run()
```

## 最佳实践

1. **错误恢复**：始终实现错误处理和缓存机制
2. **性能优化**：使用并发获取提高性能
3. **个性化**：根据用户反馈调整偏好设置
4. **定期更新**：定期检查和更新新闻源
5. **监控**：记录生成日志，监控服务质量

## 支持

如有问题或需要支持，请联系：
- 邮箱：yaner_zf@foxmail.com
- 文档：https://docs.openclaw.ai/skills/china-briefing
- Issue：https://github.com/openclaw/skills/issues

---
*最后更新：2026-04-25*
*版本：v2.0*