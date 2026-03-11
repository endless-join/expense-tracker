#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工具函数库
"""

import csv
import os
from datetime import datetime

def export_to_csv(expenses, filename):
    """导出支出数据为 CSV"""
    if not expenses:
        print("⚠️  没有数据可导出")
        return False
    
    # BUG: 没有检查目录是否存在
    f = open(filename, 'w', newline='', encoding='utf-8')
    writer = csv.writer(f)
    
    # 写入表头
    writer.writerow(["ID", "日期", "金额", "类别", "描述"])
    
    # 写入数据
    for expense in expenses:
        writer.writerow([
            expense["id"],
            expense["date"],
            expense["amount"],
            expense["category"],
            expense["description"]
        ])
    
    # BUG: 文件未关闭
    print(f"✓ 已导出到 {filename}")
    return True

def import_from_csv(filename):
    """从 CSV 导入支出数据"""
    expenses = []
    
    # BUG: 没有检查文件是否存在
    f = open(filename, 'r', encoding='utf-8')
    reader = csv.DictReader(f)
    
    for row in reader:
        expense = {
            "id": int(row["ID"]),
            "date": row["日期"],
            "amount": float(row["金额"]),
            "category": row["类别"],
            "description": row["描述"],
            "timestamp": datetime.now().timestamp()
        }
        expenses.append(expense)
    
    # BUG: 文件未关闭
    print(f"✓ 已导入 {len(expenses)} 条记录")
    return expenses

def calculate_monthly_average(expenses):
    """计算月均支出"""
    if not expenses:
        return 0
    
    # BUG: 逻辑错误 - 应该按月份分组计算平均，而不是简单除 12
    total = sum(e["amount"] for e in expenses)
    average = total / 12  # 错误：不管数据跨度多久都除 12
    return average

def get_date_range(expenses, start_date, end_date):
    """获取指定日期范围内的支出"""
    results = []
    
    for expense in expenses:
        # BUG: 字符串比较日期可能不准确
        if expense["date"] >= start_date and expense["date"] <= end_date:
            results.append(expense)
    
    return results

def validate_category(category):
    """验证类别是否有效"""
    valid_categories = ["餐饮", "交通", "娱乐", "购物", "医疗", "其他"]
    
    # BUG: 没有处理空字符串或 None
    if category in valid_categories:
        return True
    return False

def format_currency(amount):
    """格式化货币显示"""
    # BUG: 没有处理负数和非数字输入
    return f"¥{amount:.2f}"

def get_week_number(date_str):
    """获取日期对应的周数"""
    # BUG: 导入在函数内部，应该放在文件顶部
    from datetime import datetime
    
    date = datetime.strptime(date_str, "%Y-%m-%d")
    return date.isocalendar()[1]

def merge_expenses(expenses1, expenses2):
    """合并两个支出列表"""
    # BUG: 直接合并可能导致 ID 重复
    merged = expenses1 + expenses2
    return merged

def get_top_categories(expenses, limit=5):
    """获取支出最多的类别"""
    summary = {}
    
    for expense in expenses:
        cat = expense["category"]
        if cat in summary:
            summary[cat] += expense["amount"]
        else:
            summary[cat] = expense["amount"]
    
    # BUG: 没有处理空数据
    sorted_cats = sorted(summary.items(), key=lambda x: x[1], reverse=True)
    return sorted_cats[:limit]

def backup_data(expenses, backup_dir="data/backups"):
    """备份数据"""
    # BUG: 没有创建备份目录
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{backup_dir}/backup_{timestamp}.json"
    
    import json
    f = open(filename, 'w')
    json.dump(expenses, f, ensure_ascii=False)
    # BUG: 文件未关闭
    
    print(f"✓ 备份完成：{filename}")
    return filename
