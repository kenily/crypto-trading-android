#!/usr/bin/env python3
"""
Crypto Trading Suite - Android Edition
运行方式: python main.py
"""
import sys
import os

# 导入所有模块
from trading import GridTrading, SmartMoneyTracker, ArbitrageScanner
from scanner import WhaleDetector, PumpDetector, RugPullDetector, ContractSecurityChecker
from portfolio import Portfolio, CryptoPortfolio
from alerter import TelegramNotifier, PriceWatcher

def main():
    print("=" * 50)
    print("🚀 Crypto Trading Suite - Android")
    print("=" * 50)
    print()
    print("选择功能:")
    print("1. 交易机器人")
    print("2. 监控工具")
    print("3. 风险检测")
    print("4. 投资组合")
    print("5. 价格提醒")
    print("0. 退出")
    print()
    
    choice = input("请选择 (0-5): ")
    
    if choice == "1":
        print("\n📊 交易机器人")
        print("- 网格交易")
        print("- 智能追踪")
        print("- 套利扫描")
    elif choice == "2":
        print("\n👀 监控工具")
        print("- 大额交易检测")
        print("- 土狗检测")
    elif choice == "3":
        print("\n🛡️ 风险检测")
        print("- 合约安全")
        print("- RugPull检测")
    elif choice == "4":
        print("\n📈 投资组合")
        print("- 资产管理")
    elif choice == "5":
        print("\n🔔 价格提醒")
        print("- Telegram通知")
    
    print("\n" + "=" * 50)
    print("Android版本运行成功!")
    print("=" * 50)

if __name__ == "__main__":
    main()
