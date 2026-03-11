#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工具函数库 (修复版)

修复内容:
- 所有文件操作使用 with 语句
- 添加目录存在性检查
- 添加文件存在性检查
- 修复月均计算逻辑
- 添加空数据处理
- 移除函数内部导入
"""

import csv
import json
import os
from datetime import datetime

def export_to_csv(expenses, filename):
    """导出支出数据为 CSV"""
    if not expenses:
        print("⚠️  没有数据可导出")
        return False
    
    # ✅ 修复：确保目录存在
    try:
        os.makedirs(os.path.dirname(filename), exist_ok=True)
    except OSError:
        pass  # 如果目录名为空则跳过
    
    # ✅ 修复：使用 with 语句
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            # 写入表头
            writer.writerow(["ID", "日期", "金额", "类别", "描述"])
            
            # 写入数据
            for expense in expenses:
                writer.writerow([
                    expense.get("id", ""),
                    expense.get("date", ""),
                    expense.get("amount", ""),
                    expense.get("category", ""),
                    expense.get("description", "")
                ])
        
        print(f"✓ 已导出到 {filename}")
        return True
    except IOError as e:
        print(f"❌ 导出失败：{e}")
        return False

def import_from_csv(filename):
    """从 CSV 导入支出数据"""
    # ✅ 修复：检查文件是否存在
    if not os.path.exists(filename):
        print(f"❌ 文件不存在：{filename}")
        return []
    
    expenses = []
    
    # ✅ 修复：使用 with 语句
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                try:
                    expense = {
                        "id": int(row.get("ID", 0)),
                        "date": row.get("日期", ""),
                        "amount": float(row.get("金额", 0)),
                        "category": row.get("类别", ""),
                        "description": row.get("描述", ""),
                        "timestamp": datetime.now().timestamp()
                    }
                    expenses.append(expense)
                except (ValueError, TypeError) as e:
                    print(f"⚠️  跳过无效行：{e}")
                    continue
        
        print(f"✓ 已导入 {len(expenses)} 条记录")
        return expenses
    except IOError as e:
        print(f"❌ 导入失败：{e}")
        return []

def calculate_monthly_average(expenses):
    """计算月均支出"""
    if not expenses:
        return 0
    
    # ✅ 修复：正确计算实际月份跨度
    try:
        dates = [e["date"] for e in expenses if "date" in e]
        if not dates:
            return 0
        
        min_date = min(dates)
        max_date = max(dates)
        
        # 计算实际月份跨度
        start = datetime.strptime(min_date, "%Y-%m-%d")
        end = datetime.strptime(max_date, "%Y-%m-%d")
        months = (end.year - start.year) * 12 + (end.month - start.month) + 1
        
        if months <= 0:
            months = 1
        
        total = sum(e.get("amount", 0) for e in expenses)
        average = total / months
        
        return average
    except (ValueError, KeyError) as e:
        print(f"⚠️  计算月均失败：{e}")
        return 0

def get_date_range(expenses, start_date, end_date):
    """获取指定日期范围内的支出"""
    results = []
    
    try:
        # ✅ 修复：转换为日期对象进行比较，更准确
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        
        for expense in expenses:
            expense_date = datetime.strptime(expense.get("date", ""), "%Y-%m-%d")
            if start <= expense_date <= end:
                results.append(expense)
    except ValueError as e:
        print(f"❌ 日期格式错误：{e}")
        return []
    
    return results

def validate_category(category):
    """验证类别是否有效"""
    valid_categories = ["餐饮", "交通", "娱乐", "购物", "医疗", "其他"]
    
    # ✅ 修复：处理空字符串或 None
    if not category or not isinstance(category, str):
        return False
    
    return category.strip() in valid_categories

def format_currency(amount):
    """格式化货币显示"""
    # ✅ 修复：处理负数和非数字输入
    try:
        amount = float(amount)
        return f"¥{amount:.2f}"
    except (TypeError, ValueError):
        return "¥0.00"

def get_week_number(date_str):
    """获取日期对应的周数"""
    # ✅ 修复：导入移到文件顶部（已在顶部导入）
    try:
        date = datetime.strptime(date_str, "%Y-%m-%d")
        return date.isocalendar()[1]
    except ValueError as e:
        print(f"❌ 日期格式错误：{e}")
        return 0

def merge_expenses(expenses1, expenses2):
    """合并两个支出列表"""
    # ✅ 修复：重新编号避免 ID 重复
    merged = []
    next_id = 1
    
    # 添加第一个列表
    for expense in expenses1:
        new_expense = expense.copy()
        new_expense["id"] = next_id
        merged.append(new_expense)
        next_id += 1
    
    # 添加第二个列表
    for expense in expenses2:
        new_expense = expense.copy()
        new_expense["id"] = next_id
        merged.append(new_expense)
        next_id += 1
    
    return merged

def get_top_categories(expenses, limit=5):
    """获取支出最多的类别"""
    if not expenses:
        print("⚠️  没有支出数据")
        return []
    
    summary = {}
    
    for expense in expenses:
        cat = expense.get("category", "未分类")
        amount = expense.get("amount", 0)
        if cat in summary:
            summary[cat] += amount
        else:
            summary[cat] = amount
    
    sorted_cats = sorted(summary.items(), key=lambda x: x[1], reverse=True)
    return sorted_cats[:limit]

def backup_data(expenses, backup_dir="data/backups"):
    """备份数据"""
    # ✅ 修复：创建备份目录
    try:
        os.makedirs(backup_dir, exist_ok=True)
    except OSError as e:
        print(f"❌ 创建备份目录失败：{e}")
        return None
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{backup_dir}/backup_{timestamp}.json"
    
    # ✅ 修复：使用 with 语句
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(expenses, f, ensure_ascii=False, indent=2)
        
        print(f"✓ 备份完成：{filename}")
        return filename
    except IOError as e:
        print(f"❌ 备份失败：{e}")
        return None

def get_expense_by_id(expenses, expense_id):
    """根据 ID 查找支出"""
    for expense in expenses:
        if expense.get("id") == expense_id:
            return expense
    return None

def calculate_statistics(expenses):
    """计算统计信息"""
    if not expenses:
        return {
            "total": 0,
            "average": 0,
            "max": 0,
            "min": 0,
            "count": 0
        }
    
    amounts = [e.get("amount", 0) for e in expenses]
    
    return {
        "total": sum(amounts),
        "average": sum(amounts) / len(amounts),
        "max": max(amounts),
        "min": min(amounts),
        "count": len(amounts)
    }

def filter_by_category(expenses, category):
    """按类别筛选支出"""
    if not category:
        return expenses
    
    return [e for e in expenses if e.get("category") == category]

def get_recent_expenses(expenses, days=7):
    """获取最近 N 天的支出"""
    if not expenses:
        return []
    
    cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
    
    return [
        e for e in expenses 
        if e.get("timestamp", 0) >= cutoff_date
    ]
