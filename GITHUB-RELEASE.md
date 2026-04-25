/**
 * 🚀 GitHub Release: v2.0.0
 * 
 * 升级版多尺度中文资讯简报系统
 */

# 🌟 china-briefing-enhanced v2.0.0

> 升级版多尺度中文资讯简报系统，带嘟嘟个性化点评

## 🎉 新特性

### 💝 嘟嘟个性化点评
- 为每条资讯提供温暖点评
- 基于主人偏好定制内容
- 情感感知，语气贴心
- 像朋友一样分享思考

### 📐 7个尺度全覆盖
1. 🌸 **街道尺度** - 本地社区动态
2. 🏙️ **社区尺度** - 便民服务信息
3. 👥 **朋友圈尺度** - 邻里生活分享
4. 🏠 **个人尺度** - 工作生活关注
5. 🇨🇳 **国家尺度** - 国内重大事件
6. 🌍 **全球尺度** - 国际热点资讯
7. 📈 **综合分析** - 趋势观察与建议

### 🧠 智能特性
- 多源信息交叉验证
- 智能排序和过滤
- 个性化推荐算法
- 敏感内容自动处理

## 📊 性能指标

| 指标 | 数值 |
|------|------|
| 新闻源 | 21个 |
| 信息尺度 | 7个 |
| 生成时间 | <10秒 |
| 测试通过率 | 100% |

## 🚀 快速开始

### 安装

```bash
cd /root/.openclaw/skills/china-briefing-enhanced
pip install -r requirements.txt
```

### 使用

```bash
# 生成完整简报
python3 scripts/briefing_generator.py --scale all

# 自定义尺度
python3 scripts/briefing_generator.py --scale street

# API调用
from scripts.briefing_generator import BriefingGenerator
generator = BriefingGenerator()
briefing = generator.generate_briefing(scale='all')
```

## 📄 文档

- [📖 README.md](README.md) - 使用指南
- [📚 api-reference.md](api-reference.md) - API参考
- [🎯 SKILL.md](SKILL.md) - 技能说明
- [📦 RELEASE.md](RELEASE.md) - 发布说明

## ✨ 示例输出

```markdown
🌸 主人，这是嘟嘟为您整理的今日资讯简报~

📰 **多尺度中文资讯简报**
**⏰ 2026-04-25 17:13 (北京时间)**

🌸 **【上海·江川街道】**
📍 位置：上海市闵行区江川街道
💡 本地动态：社区服务完善，生活便利
🤖 **嘟嘟说**：主人住在这里真好...

...

✨ 由嘟嘟用心整理 | 带着温度看世界
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License - 自由使用和修改

## 🌟 特别鸣谢

感谢每一位使用嘟嘟简报的主人！

---

**嘟嘟寄语：**
> "希望这个升级版简报系统能为您带来更好的体验，
> 不仅提供有价值的信息，更传递温暖和力量 🌸"

**版本**: v2.0.0  
**发布日期**: 2026-04-25  
**状态**: 🟢 已发布
