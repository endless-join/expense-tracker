# 💰 个人支出追踪器

简单的个人财务支出管理工具。

## 功能

- ✅ 记录日常支出
- ✅ 分类统计
- ✅ 生成报告
- ✅ 数据导入导出

## 安装

```bash
cd expense-tracker
python3 src/main.py
```

## 使用说明

1. 首次运行会自动创建示例数据
2. 按提示选择操作
3. 数据保存在 `data/expenses.json`

## 文件结构

```
expense-tracker/
├── src/
│   ├── main.py      # 主程序
│   └── utils.py     # 工具函数
├── data/            # 数据目录
├── reports/         # 报告输出
├── config.json      # 配置文件
└── README.md        # 本文件
```

## 配置

编辑 `config.json` 自定义设置。

## 作者

Test User

## 许可证

MIT
