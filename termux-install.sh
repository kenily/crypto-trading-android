#!/bin/bash
# Crypto Trading Suite - Termux 一键安装脚本
# 在Termux中运行: bash termux-install.sh

echo "🚀 安装 Crypto Trading Suite..."

# 更新
pkg update -y
pkg upgrade -y

# 安装Python
pkg install python -y
pkg install python-pip -y

# 安装依赖
pip install requests pandas numpy ccxt python-telegram-bot

# 下载代码（需要先放到手机存储）
echo ""
echo "✅ 安装完成!"
echo ""
echo "运行: python main.py"
