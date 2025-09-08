#!/bin/bash
# 自动生成菜单器 - 简便启动脚本

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# 切换到项目目录
cd "$SCRIPT_DIR"

# 启动应用
echo "🍽️ 正在启动自动生成菜单器..."
echo "📂 当前目录: $SCRIPT_DIR"

# 检查Python环境
if command -v python3 &> /dev/null; then
    python3 run.py
elif command -v python &> /dev/null; then
    python run.py
else
    echo "❌ 错误: 未找到Python环境"
    echo "请先安装Python"
    read -p "按回车键退出..."
    exit 1
fi

echo "👋 菜单器已关闭"
read -p "按回车键退出..."
