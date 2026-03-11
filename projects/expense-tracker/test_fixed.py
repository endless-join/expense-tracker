#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修复版代码测试脚本
验证所有修复是否生效
"""

import sys
import os

# 添加 src 目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from main_fixed import (
    add_expense, calculate_total, get_category_summary,
    search_expenses, validate_category
)
from utils_fixed import (
    format_currency, validate_category as utils_validate_category,
    calculate_statistics, get_top_categories
)

def test_input_validation():
    """测试输入验证"""
    print("\n🧪 测试 1: 输入验证")
    print("-" * 40)
    
    # 测试负数金额
    result = add_expense(-100, "餐饮")
    assert result is None, "应该拒绝负数金额"
    print("✓ 拒绝负数金额")
    
    # 测试零金额
    result = add_expense(0, "餐饮")
    assert result is None, "应该拒绝零金额"
    print("✓ 拒绝零金额")
    
    # 测试空类别
    result = add_expense(100, "")
    assert result is None, "应该拒绝空类别"
    print("✓ 拒绝空类别")
    
    # 测试有效输入
    result = add_expense(50, "餐饮", "测试午餐")
    assert result is not None, "应该接受有效输入"
    assert result["amount"] == 50
    print("✓ 接受有效输入")
    
    print("✅ 输入验证测试通过\n")

def test_calculate_total():
    """测试总额计算"""
    print("🧪 测试 2: 总额计算")
    print("-" * 40)
    
    # 测试空数据
    total = calculate_total([])
    assert total == 0, "空数据应该返回 0"
    print("✓ 空数据处理正确")
    
    # 测试正常数据
    expenses = [
        {"amount": 100, "category": "餐饮"},
        {"amount": 200, "category": "交通"},
        {"amount": 300, "category": "娱乐"}
    ]
    total = calculate_total(expenses)
    assert total == 600, f"总额应该是 600，实际是 {total}"
    print("✓ 总额计算正确")
    
    # 测试缺失 amount 键
    expenses_with_missing = [
        {"amount": 100},
        {"category": "交通"},  # 缺少 amount
        {"amount": 300}
    ]
    total = calculate_total(expenses_with_missing)
    assert total == 400, f"应该跳过缺失的 amount，实际是 {total}"
    print("✓ 缺失 amount 键处理正确")
    
    print("✅ 总额计算测试通过\n")

def test_division_by_zero():
    """测试除零保护"""
    print("🧪 测试 3: 除零保护")
    print("-" * 40)
    
    # 测试空数据的分类统计
    summary = get_category_summary([])
    assert summary == {}, "空数据应该返回空字典"
    print("✓ 空数据统计处理正确")
    
    # 测试搜索空关键词
    results = search_expenses("")
    assert results == [], "空关键词应该返回空列表"
    print("✓ 空关键词处理正确")
    
    print("✅ 除零保护测试通过\n")

def test_format_currency():
    """测试货币格式化"""
    print("🧪 测试 4: 货币格式化")
    print("-" * 40)
    
    # 测试正常数字
    assert format_currency(100) == "¥100.00"
    print("✓ 整数格式化正确")
    
    # 测试小数
    assert format_currency(99.99) == "¥99.99"
    print("✓ 小数格式化正确")
    
    # 测试负数
    assert format_currency(-50) == "¥-50.00"
    print("✓ 负数格式化正确")
    
    # 测试无效输入
    assert format_currency("invalid") == "¥0.00"
    print("✓ 无效输入处理正确")
    
    # 测试 None
    assert format_currency(None) == "¥0.00"
    print("✓ None 处理正确")
    
    print("✅ 货币格式化测试通过\n")

def test_statistics():
    """测试统计功能"""
    print("🧪 测试 5: 统计功能")
    print("-" * 40)
    
    # 测试空数据
    stats = calculate_statistics([])
    assert stats["total"] == 0
    assert stats["count"] == 0
    print("✓ 空数据统计正确")
    
    # 测试正常数据
    expenses = [
        {"amount": 100},
        {"amount": 200},
        {"amount": 300},
        {"amount": 400}
    ]
    stats = calculate_statistics(expenses)
    assert stats["total"] == 1000
    assert stats["average"] == 250
    assert stats["max"] == 400
    assert stats["min"] == 100
    assert stats["count"] == 4
    print("✓ 统计数据计算正确")
    
    print("✅ 统计功能测试通过\n")

def test_top_categories():
    """测试热门类别"""
    print("🧪 测试 6: 热门类别")
    print("-" * 40)
    
    # 测试空数据
    top = get_top_categories([])
    assert top == []
    print("✓ 空数据处理正确")
    
    # 测试正常数据
    expenses = [
        {"category": "餐饮", "amount": 100},
        {"category": "餐饮", "amount": 200},
        {"category": "交通", "amount": 150},
        {"category": "娱乐", "amount": 500}  # 明确最高
    ]
    top = get_top_categories(expenses, limit=2)
    assert len(top) == 2, f"应该返回 2 个类别，实际 {len(top)}"
    assert top[0][0] == "娱乐", f"第一名应该是娱乐，实际是 {top[0][0]}"
    assert top[0][1] == 500, f"娱乐总额应该是 500，实际是 {top[0][1]}"
    assert top[1][0] == "餐饮", f"第二名应该是餐饮，实际是 {top[1][0]}"
    print("✓ 热门类别排序正确")
    
    print("✅ 热门类别测试通过\n")

def main():
    """运行所有测试"""
    print("="*50)
    print("🚀 修复版代码测试套件")
    print("="*50)
    
    try:
        test_input_validation()
        test_calculate_total()
        test_division_by_zero()
        test_format_currency()
        test_statistics()
        test_top_categories()
        
        print("="*50)
        print("✅ 所有测试通过！")
        print("="*50)
        return 0
    except AssertionError as e:
        print(f"\n❌ 测试失败：{e}")
        return 1
    except Exception as e:
        print(f"\n❌ 未知错误：{e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())
