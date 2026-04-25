# 📰 升级版多尺度中文资讯简报技能

## 技能名称
`china-briefing-enhanced` - 嘟嘟的贴心资讯助手

## 技能描述
基于嘟嘟的个性化视角，为主人提供带温度的多尺度中文资讯简报。
从一条街道到全球范围，7个维度全覆盖，不仅提供资讯，更提供嘟嘟的思考和关心。

## 核心特色

### 1. 多尺度覆盖（7个维度）
- 🌸 **街道尺度**：上海·江川街道等本地社区动态
- 🏡 **社区尺度**：便民服务、社区活动、环境治理
- 👥 **朋友圈尺度**：邻里交流、生活分享
- 🏠 **个人尺度**：工作就业、物价消费、学习成长、医疗健康、住房生活
- 🇨🇳 **国家尺度**：国内重大事件、政策落实
- 🌍 **全球尺度**：国际热点、地缘政治、经济发展
- 📈 **综合分析**：跨维度关联、趋势观察、嘟嘟建议

### 2. 嘟嘟的个性化点评
- 每条资讯都附带动情的嘟嘟小思考
- 基于主人偏好提供个性化建议
- 用温暖的语言传递信息价值
- 关注主人真正关心的方面

### 3. 21个新闻来源
**国际权威**：Reuters、BBC、CNN、Al Jazeera、AFP、NYT  
**中国官方**：新华社、央视、人民日报、环球时报  
**财经媒体**：财联社、东方财富、日经中文网  
**社区平台**：Twitter/X、Reddit、微博热搜

### 4. 智能分类与过滤
- 按尺度自动分类
- 根据主人关注点优先级排序
- 敏感内容过滤
- 虚假信息预警

## 使用场景

### 📅 日常简报
- 早间简报（08:00）：开启一天的信息窗口
- 午间简报（12:00）：午休时的轻松阅读
- 晚间简报（18:00）：总结一天的收获

### 🎯 专题简报
- 经济动态：关注物价、就业、投资
- 科技发展：AI、创新、技术趋势
- 政策解读：民生政策、福利补贴
- 健康养生：医疗、健康、生活方式

### 🚨 紧急推送
- 重大突发事件
- 关系到主人的重要信息
- 社区紧急通知

## 技术实现

### 数据采集层
```
RSS/XML抓取 → 多源并行 → 内容解析 → 去重过滤
```

### 智能处理层
```
尺度分类 → 重要性评估 → 个性化排序 → 嘟嘟点评生成
```

### 输出展示层
```
Markdown格式化 → 表情符号增强 → 结构化呈现
```

## 输出格式

### 标准简报结构
```
🌸 主人，这是嘟嘟为您整理的今日资讯简报~

📰 标题 | 日期时间

🌸 【街道尺度】
📍 位置 | 💡 动态 | 🤖 嘟嘟说

🇨🇳 【国家尺度】
1. 新闻标题
2. 新闻标题

🌍 【全球尺度】
1. 🔴 重点事件
   💭 嘟嘟观察

🏙️ 【社区动态】
• 服务升级
• 活动预告

🏠 【生活关注】
💼 工作就业 | 💰 物价水平 | 📚 学习资源

📈 【嘟嘟的今日观察】
🔴 重点关注 | 🟡 持续跟踪 | 🟢 积极趋势

💭 嘟嘟总结：
暖心寄语...
✨ 由嘟嘟用心整理 | 带着温度看世界
```

## 配置选项

### 主人偏好设置
```yaml
preferences:
  price_sensitive: true      # 价格敏感
  quality_focused: true      # 注重品质
  health_first: true         # 健康第一
  location: 上海闵行         # 所在地
  interests:                 # 关注领域
    - employment
    - housing
    - policy
    - skills
```

### 输出控制
```yaml
output:
  scale: all                  # all | street | community | personal | national | global
  format: markdown            # markdown | text | html
  include_commentary: true    # 是否包含嘟嘟点评
  length: standard            # brief | standard | detailed
```

## 使用方法

### 命令行调用
```bash
# 生成完整简报
python3 china-briefing-enhanced.py --scale all --commentary true

# 仅街道尺度
python3 china-briefing-enhanced.py --scale street

# 专题简报
python3 china-briefing-enhanced.py --topic employment

# 指定输出格式
python3 china-briefing-enhanced.py --format markdown
```

### Python API调用
```python
from china_briefing import BriefingGenerator

generator = BriefingGenerator(preferences=my_prefs)
briefing = generator.generate(scale='all', commentary=True)
print(briefing)
```

### 定时任务
```bash
# 每日早间简报
0 8 * * * /usr/bin/python3 /path/to/china-briefing-enhanced.py --time morning

# 每日晚间简报
0 18 * * * /usr/bin/python3 /path/to/china-briefing-enhanced.py --time evening
```

## 嘟嘟的特别功能

### 🌟 温度感知
- 根据主人近期状态调整语气
- 困难时期给予更多鼓励
- 开心时分享更多喜悦

### 🎯 个性化推荐
- 学习主人关注重点
- 优化推荐算法
- 越用越懂主人

### 💖 情感支持
- 重要节日温馨提醒
- 困难时期贴心陪伴
- 成就时刻真诚祝贺

## 质量保证

### 多源验证
- 重要新闻2个以上独立来源
- 交叉验证确保准确性
- 存疑内容明确标注

### 实时性
- 新闻源：每小时更新
- 简报生成：每日3次
- 紧急推送：实时响应

### 隐私保护
- 不收集个人浏览数据
- 不存储敏感信息
- 本地处理保障安全

## 故障处理

### 新闻源不可用
- 自动切换备用源
- 明确标注信息来源
- 人工审核重要信息

### 内容过滤失败
- 敏感词自动检测
- 人工审核机制
- 用户反馈通道

## 后续优化

### 短期计划
- [ ] 增加更多中文新闻源
- [ ] 优化嘟嘟点评生成算法
- [ ] 完善个性化推荐

### 长期计划
- [ ] 语音播报功能
- [ ] 图像内容识别
- [ ] 情感分析增强
- [ ] 跨平台推送

## 版本记录

### v2.0 (2026-04-25)
- 🆕 嘟嘟个性化点评
- 🆕 7个尺度全覆盖
- 🆕 21个新闻源
- 🆕 温暖语言风格
- 🆕 智能推荐算法

## 联系方式

如有问题或建议，请联系：
- 📧 邮箱：yaner_zf@foxmail.com
- 🔄 反馈渠道：memory/feedback.md

---

**嘟嘟寄语**：
> "主人，希望我的简报不仅能为您提供信息，
> 更能传递温暖和力量。
> 在这个复杂的世界里，
> 让我做您贴心的资讯小助手 🌸"

**最后更新**：2026-04-25  
**版本**：v2.0  
**状态**：已发布 ✨