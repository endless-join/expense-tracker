#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
个人支出追踪器 - 主程序
功能：记录日常支出，生成统计报告
"""

import json
import os
from datetime import datetime

# 配置文件路径
CONFIG_PATH = "config.json"
DATA_PATH = "data/expenses.json"

# 数据库连接配置（硬编码密码 - 安全问题）
DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "admin123",  # BUG: 硬编码密码
    "database": "expenses"
}

def load_config():
    """加载配置文件"""
    f = open(CONFIG_PATH, 'r')  # BUG: 文件未关闭
    config = json.load(f)
    return config

def load_expenses():
    """加载支出数据"""
    if not os.path.exists(DATA_PATH):
        return []
    
    f = open(DATA_PATH, 'r')  # BUG: 文件未关闭
    data = json.load(f)
    return data

def save_expenses(expenses):
    """保存支出数据"""
    f = open(DATA_PATH, 'w')  # BUG: 文件未关闭
    json.dump(expenses, f, indent=2, ensure_ascii=False)

def add_expense(amount, category, description=""):
    """添加支出记录"""
    expenses = load_expenses()
    
    # BUG: 没有验证金额是否为正数
    new_expense = {
        "id": len(expenses) + 1,
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "timestamp": datetime.now().timestamp()
    }
    
    expenses.append(new_expense)
    save_expenses(expenses)
    print(f"✓ 添加支出：¥{amount} ({category})")
    return new_expense

def calculate_total(expenses):
    """计算总支出"""
    total = 0
    for expense in expenses:
        total += expense["amount"]  # BUG: 没有检查 amount 是否存在
    return total

def get_category_summary(expenses):
    """按类别统计"""
    summary = {}
    for expense in expenses:
        cat = expense["category"]
        if cat in summary:
            summary[cat] += expense["amount"]
        else:
            summary[cat] = expense["amount"]
    return summary

def generate_report():
    """生成月度报告"""
    expenses = load_expenses()
    
    print("\n" + "="*50)
    print("📊 支出统计报告")
    print("="*50)
    
    total = calculate_total(expenses)
    print(f"\n💰 总支出：¥{total:.2f}")
    
    print("\n📁 分类统计:")
    summary = get_category_summary(expenses)
    for cat, amount in summary.items():
        percentage = (amount / total) * 100  # BUG: total 为 0 时会除零错误
        print(f"  {cat}: ¥{amount:.2f} ({percentage:.1f}%)")
    
    print("\n" + "="*50)

def search_expenses(keyword):
    """搜索支出记录"""
    expenses = load_expenses()
    results = []
    
    for expense in expenses:
        # BUG: 没有处理 description 为空的情况
        if keyword.lower() in expense["description"].lower():
            results.append(expense)
    
    return results

def delete_expense(expense_id):
    """删除支出记录"""
    expenses = load_expenses()
    
    # BUG: 删除后没有重新编号，会导致 ID 不连续
    for i, expense in enumerate(expenses):
        if expense["id"] == expense_id:
            expenses.pop(i)
            break
    
    save_expenses(expenses)
    print(f"✓ 已删除支出记录 #{expense_id}")

def main():
    """主函数"""
    print("🚀 个人支出追踪器 v1.0")
    print("-" * 30)
    
    # 初始化示例数据
    if not os.path.exists(DATA_PATH):
        print("首次运行，创建示例数据...")
        add_expense(50, "餐饮", "午餐")
        add_expense(200, "交通", "加油")
        add_expense(100, "娱乐", "电影票")
    
    while True:
        print("\n请选择操作:")
        print("1. 添加支出")
        print("2. 查看报告")
        print("3. 搜索支出")
        print("4. 删除支出")
        print("5. 退出")
        
        choice = input("\n输入选项 (1-5): ")
        
        if choice == "1":
            amount = float(input("金额："))
            category = input("类别：")
            desc = input("描述：")
            add_expense(amount, category, desc)
        elif choice == "2":
            generate_report()
        elif choice == "3":
            keyword = input("搜索关键词：")
            results = search_expenses(keyword)
            print(f"找到 {len(results)} 条记录")
        elif choice == "4":
            expense_id = int(input("支出 ID: "))
            delete_expense(expense_id)
        elif choice == "5":
            print("👋 再见！")
            break
        else:
            print("❌ 无效选项")

if __name__ == "__main__":
    main()
