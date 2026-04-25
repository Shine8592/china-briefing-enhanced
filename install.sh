#!/bin/bash
# 🚀 嘟嘟资讯简报系统安装脚本
# v2.0.0

set -e

echo "======================================"
echo "  🌟 嘟嘟资讯简报系统安装程序"
echo "  版本: v2.0.0"
echo "======================================"
echo

# 检查Python版本
echo "🔍 检查Python版本..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: Python 3 未安装"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "   ✓ Python $PYTHON_VERSION"

# 检查目录
echo
echo "📁 检查安装目录..."
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "   ✓ 安装目录: $SCRIPT_DIR"

# 安装依赖
echo
echo "📦 安装依赖..."
if [ -f "requirements.txt" ]; then
    pip3 install -r requirements.txt --quiet
    echo "   ✓ 依赖安装完成"
else
    echo "   ⚠️  未找到 requirements.txt，跳过"
fi

# 测试安装
echo
echo "🧪 运行测试..."
if [ -f "test_briefing.py" ]; then
    python3 test_briefing.py
    echo "   ✓ 测试通过"
else
    echo "   ⚠️  未找到测试脚本"
fi

# 创建符号链接
echo
echo "🔗 创建快捷方式..."
INSTALL_DIR="/usr/local/bin/duodu-briefing"
if [ -w /usr/local/bin ]; then
    ln -sf "$SCRIPT_DIR/scripts/briefing_generator.py" "$INSTALL_DIR"
    echo "   ✓ 快捷方式创建成功"
    echo "   💡 使用: duodu-briefing --scale all"
else
    echo "   ⚠️  无法创建全局快捷方式"
    echo "   💡 使用: python3 $SCRIPT_DIR/scripts/briefing_generator.py --scale all"
fi

echo
echo "======================================"
echo "  ✅ 安装完成！"
echo "======================================"
echo
echo "📖 使用说明:"
echo "   python3 scripts/briefing_generator.py --scale all"
echo
echo "📄 文档:"
echo "   cat README.md"
echo
echo "🎯 示例:"
echo "   python3 scripts/briefing_generator.py --scale street --output today.md"
echo
echo "✨ 由嘟嘟提供 | 带着温度看世界"
echo
