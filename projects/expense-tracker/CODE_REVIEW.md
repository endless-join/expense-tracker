# 🔍 代码审查报告

**项目**: 个人支出追踪器  
**审查日期**: 2026-03-11  
**审查人**: AI Assistant

---

## 📊 审查概览

| 类别 | 问题数 | 严重程度 |
|------|--------|----------|
| 资源泄漏 | 7 | 🔴 高 |
| 安全问题 | 3 | 🔴 高 |
| 逻辑错误 | 4 | 🟡 中 |
| 异常处理 | 5 | 🟡 中 |
| 代码规范 | 3 | 🟢 低 |

**总计**: 22 个问题

---

## 🔴 严重问题 (Critical)

### 1. 资源泄漏 - 文件未关闭

**位置**: `src/main.py` 多处

```python
# ❌ 错误代码
def load_config():
    f = open(CONFIG_PATH, 'r')
    config = json.load(f)
    return config  # 文件未关闭！

# ✅ 修复方案
def load_config():
    with open(CONFIG_PATH, 'r') as f:
        config = json.load(f)
    return config
```

**影响**: 文件句柄泄漏，长时间运行会导致系统资源耗尽

**出现位置**:
- `main.py`: `load_config()`, `load_expenses()`, `save_expenses()`
- `utils.py`: `export_to_csv()`, `import_from_csv()`, `backup_data()`

---

### 2. 安全问题 - 硬编码敏感信息

**位置**: `src/main.py`, `config.json`

```python
# ❌ 错误代码 (main.py)
DB_CONFIG = {
    "password": "admin123",  # 硬编码密码
}

# ❌ 错误代码 (config.json)
{
  "api_key": "sk_test_123456789abcdef",  // 硬编码 API 密钥
  "api_secret": "secret_xyz_987654321",  // 硬编码密钥
}
```

**风险**: 
- 源代码泄露会导致凭证泄露
- 无法根据不同环境配置

**修复方案**:
```python
# 使用环境变量
import os
DB_CONFIG = {
    "password": os.getenv("DB_PASSWORD")
}

# 或使用配置文件（不加入版本控制）
```

---

### 3. 除零错误

**位置**: `src/main.py:72`

```python
# ❌ 错误代码
def generate_report():
    total = calculate_total(expenses)
    for cat, amount in summary.items():
        percentage = (amount / total) * 100  # total=0 时崩溃！
```

**修复方案**:
```python
# ✅ 修复
if total > 0:
    percentage = (amount / total) * 100
else:
    percentage = 0
```

---

## 🟡 中等问题 (Major)

### 4. 缺少输入验证

**位置**: `src/main.py:45`

```python
# ❌ 没有验证金额
def add_expense(amount, category, description=""):
    new_expense = {
        "amount": amount,  # 可能是负数或 None
    }
```

**修复方案**:
```python
def add_expense(amount, category, description=""):
    if not isinstance(amount, (int, float)) or amount <= 0:
        raise ValueError("金额必须是正数")
    if not category or not category.strip():
        raise ValueError("类别不能为空")
```

---

### 5. 键访问没有检查

**位置**: `src/main.py:65`

```python
# ❌ 直接访问可能不存在的键
def calculate_total(expenses):
    for expense in expenses:
        total += expense["amount"]  # 如果 amount 不存在会崩溃
```

**修复方案**:
```python
def calculate_total(expenses):
    for expense in expenses:
        total += expense.get("amount", 0)
```

---

### 6. 字符串描述可能为空

**位置**: `src/main.py:88`

```python
# ❌ 没有处理 None 或空字符串
def search_expenses(keyword):
    for expense in expenses:
        if keyword.lower() in expense["description"].lower():  # description 可能为 None
```

**修复方案**:
```python
def search_expenses(keyword):
    for expense in expenses:
        desc = expense.get("description") or ""
        if keyword.lower() in desc.lower():
```

---

### 7. 逻辑错误 - 月均计算

**位置**: `src/utils.py:52`

```python
# ❌ 错误逻辑
def calculate_monthly_average(expenses):
    total = sum(e["amount"] for e in expenses)
    average = total / 12  # 不管数据跨度多久都除 12？
```

**修复方案**:
```python
def calculate_monthly_average(expenses):
    if not expenses:
        return 0
    
    dates = [e["date"] for e in expenses]
    min_date = min(dates)
    max_date = max(dates)
    
    # 计算实际月份跨度
    from datetime import datetime
    start = datetime.strptime(min_date, "%Y-%m-%d")
    end = datetime.strptime(max_date, "%Y-%m-%d")
    months = (end.year - start.year) * 12 + (end.month - start.month) + 1
    
    if months <= 0:
        months = 1
    
    return sum(e["amount"] for e in expenses) / months
```

---

### 8. ID 管理问题

**位置**: `src/main.py:103`

```python
# ❌ 删除后 ID 不连续，新添加的 ID 可能重复
def delete_expense(expense_id):
    for i, expense in enumerate(expenses):
        if expense["id"] == expense_id:
            expenses.pop(i)
            break
    # 没有重新编号！
```

**修复方案**:
```python
def delete_expense(expense_id):
    expenses = load_expenses()
    expenses = [e for e in expenses if e["id"] != expense_id]
    # 重新编号
    for i, expense in enumerate(expenses, 1):
        expense["id"] = i
    save_expenses(expenses)
```

---

### 9. 目录不存在时崩溃

**位置**: `src/utils.py:14`, `utils.py:106`

```python
# ❌ 没有检查/创建目录
def export_to_csv(expenses, filename):
    f = open(filename, 'w', ...)  # 如果目录不存在会崩溃
```

**修复方案**:
```python
def export_to_csv(expenses, filename):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w', ...) as f:
```

---

### 10. 文件不存在时没有处理

**位置**: `src/utils.py:29`

```python
# ❌ 直接打开不存在的文件
def import_from_csv(filename):
    f = open(filename, 'r', encoding='utf-8')  # FileNotFoundError
```

**修复方案**:
```python
def import_from_csv(filename):
    if not os.path.exists(filename):
        raise FileNotFoundError(f"文件不存在：{filename}")
    with open(filename, 'r', encoding='utf-8') as f:
```

---

## 🟢 低优先级问题 (Minor)

### 11. 导入位置不当

**位置**: `src/utils.py:74`

```python
# ❌ 导入在函数内部
def get_week_number(date_str):
    from datetime import datetime  # 应该在文件顶部
```

---

### 12. 合并可能导致 ID 重复

**位置**: `src/utils.py:82`

```python
# ❌ 简单合并
def merge_expenses(expenses1, expenses2):
    merged = expenses1 + expenses2  # ID 可能重复
```

---

### 13. 没有处理空数据

**位置**: `src/utils.py:90`

```python
# ❌ 没有检查空列表
def get_top_categories(expenses, limit=5):
    sorted_cats = sorted(summary.items(), ...)
    return sorted_cats[:limit]  # 空数据时返回空列表，应该提示
```

---

## 📋 修复优先级

### 立即修复 (P0)
1. ✅ 所有文件未关闭问题 (资源泄漏)
2. ✅ 硬编码密码和密钥 (安全问题)
3. ✅ 除零错误 (崩溃风险)

### 尽快修复 (P1)
4. ✅ 输入验证
5. ✅ 键访问检查
6. ✅ 目录/文件存在性检查

### 后续优化 (P2)
7. ⏳ ID 管理优化
8. ⏳ 月均计算逻辑
9. ⏳ 代码规范统一

---

## 📝 总结

这个项目的代码质量**中等偏下**，主要问题：

1. **资源管理意识薄弱** - 7 处文件未关闭
2. **安全意识不足** - 硬编码敏感信息
3. **防御性编程欠缺** - 缺少输入验证和异常处理
4. **测试覆盖不足** - 边界情况未考虑

**建议**: 
- 立即修复所有资源泄漏和安全问题
- 添加单元测试覆盖边界情况
- 引入代码审查流程
- 使用静态分析工具（如 pylint, mypy）

---

**审查完成时间**: 2026-03-11 14:30
