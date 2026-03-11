#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
个人支出追踪器 - 主程序 (修复版)
功能：记录日常支出，生成统计报告

修复内容:
- 使用 with 语句管理文件资源
- 添加输入验证
- 添加异常处理
- 修复除零错误
- 修复 ID 管理问题
- 移除硬编码密码
"""

import json
import os
from datetime import datetime

# 配置文件路径
CONFIG_PATH = "config.json"
DATA_PATH = "data/expenses.json"

# ✅ 修复：使用环境变量获取敏感信息，而不是硬编码
def get_db_config():
    """从环境变量获取数据库配置"""
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", 3306)),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD"),  # 必须设置环境变量
        "database": os.getenv("DB_NAME", "expenses")
    }

def load_config():
    """加载配置文件"""
    # ✅ 修复：使用 with 语句自动关闭文件
    try:
        with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
            config = json.load(f)
        return config
    except FileNotFoundError:
        print(f"⚠️  配置文件不存在：{CONFIG_PATH}")
        return {}
    except json.JSONDecodeError as e:
        print(f"❌ 配置文件格式错误：{e}")
        return {}

def load_expenses():
    """加载支出数据"""
    if not os.path.exists(DATA_PATH):
        return []
    
    # ✅ 修复：使用 with 语句
    try:
        with open(DATA_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except (json.JSONDecodeError, IOError) as e:
        print(f"❌ 读取数据失败：{e}")
        return []

def save_expenses(expenses):
    """保存支出数据"""
    # ✅ 修复：确保目录存在
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    
    # ✅ 修复：使用 with 语句
    try:
        with open(DATA_PATH, 'w', encoding='utf-8') as f:
            json.dump(expenses, f, indent=2, ensure_ascii=False)
    except IOError as e:
        print(f"❌ 保存数据失败：{e}")

def add_expense(amount, category, description=""):
    """添加支出记录"""
    # ✅ 修复：添加输入验证
    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError("金额必须是正数")
    except (TypeError, ValueError) as e:
        print(f"❌ 无效金额：{e}")
        return None
    
    if not category or not category.strip():
        print("❌ 类别不能为空")
        return None
    
    expenses = load_expenses()
    
    # ✅ 修复：使用最大 ID+1，避免删除后 ID 重复
    max_id = max((e["id"] for e in expenses), default=0)
    
    new_expense = {
        "id": max_id + 1,
        "amount": amount,
        "category": category.strip(),
        "description": description.strip() if description else "",
        "date": datetime.now().strftime("%Y-%m-%d"),
        "timestamp": datetime.now().timestamp()
    }
    
    expenses.append(new_expense)
    save_expenses(expenses)
    print(f"✓ 添加支出：¥{amount:.2f} ({category})")
    return new_expense

def calculate_total(expenses):
    """计算总支出"""
    total = 0
    for expense in expenses:
        # ✅ 修复：使用 .get() 避免键不存在
        total += expense.get("amount", 0)
    return total

def get_category_summary(expenses):
    """按类别统计"""
    summary = {}
    for expense in expenses:
        cat = expense.get("category", "未分类")
        amount = expense.get("amount", 0)
        if cat in summary:
            summary[cat] += amount
        else:
            summary[cat] = amount
    return summary

def generate_report():
    """生成月度报告"""
    expenses = load_expenses()
    
    if not expenses:
        print("📭 暂无支出数据")
        return
    
    print("\n" + "="*50)
    print("📊 支出统计报告")
    print("="*50)
    
    total = calculate_total(expenses)
    print(f"\n💰 总支出：¥{total:.2f}")
    
    print("\n📁 分类统计:")
    summary = get_category_summary(expenses)
    for cat, amount in summary.items():
        # ✅ 修复：避免除零错误
        if total > 0:
            percentage = (amount / total) * 100
        else:
            percentage = 0
        print(f"  {cat}: ¥{amount:.2f} ({percentage:.1f}%)")
    
    print("\n" + "="*50)

def search_expenses(keyword):
    """搜索支出记录"""
    expenses = load_expenses()
    results = []
    
    if not keyword:
        print("⚠️  搜索关键词不能为空")
        return results
    
    for expense in expenses:
        # ✅ 修复：安全处理可能为 None 的描述
        desc = expense.get("description") or ""
        if keyword.lower() in desc.lower():
            results.append(expense)
    
    return results

def delete_expense(expense_id):
    """删除支出记录"""
    expenses = load_expenses()
    
    # 检查是否存在
    found = any(e["id"] == expense_id for e in expenses)
    if not found:
        print(f"❌ 未找到支出记录 #{expense_id}")
        return False
    
    # ✅ 修复：删除后重新编号，避免 ID 重复
    expenses = [e for e in expenses if e["id"] != expense_id]
    for i, expense in enumerate(expenses, 1):
        expense["id"] = i
    
    save_expenses(expenses)
    print(f"✓ 已删除支出记录 #{expense_id}")
    return True

def validate_category(category):
    """验证类别是否有效"""
    valid_categories = ["餐饮", "交通", "娱乐", "购物", "医疗", "其他"]
    return category and category.strip() in valid_categories

def main():
    """主函数"""
    print("🚀 个人支出追踪器 v1.1 (修复版)")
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
            try:
                amount = float(input("金额："))
                category = input("类别：")
                desc = input("描述：")
                add_expense(amount, category, desc)
            except ValueError as e:
                print(f"❌ 输入错误：{e}")
        elif choice == "2":
            generate_report()
        elif choice == "3":
            keyword = input("搜索关键词：")
            results = search_expenses(keyword)
            print(f"找到 {len(results)} 条记录")
            for r in results:
                print(f"  #{r['id']} ¥{r['amount']:.2f} - {r['category']} ({r['date']})")
        elif choice == "4":
            try:
                expense_id = int(input("支出 ID: "))
                delete_expense(expense_id)
            except ValueError:
                print("❌ 请输入有效的 ID")
        elif choice == "5":
            print("👋 再见！")
            break
        else:
            print("❌ 无效选项")

if __name__ == "__main__":
    main()
