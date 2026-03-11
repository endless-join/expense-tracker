#!/bin/bash

# 外部验证脚本
# 用途：从外部验证 expense-tracker 项目是否存在且完整

PROJECT_PATH="/Users/qiang/.openclaw/workspace/projects/expense-tracker"
WORKSPACE_PATH="/Users/qiang/.openclaw/workspace"

echo "=================================================="
echo "🔍 expense-tracker 项目验证"
echo "=================================================="
echo ""

# 1. 检查项目目录
echo "✅ 检查 1: 项目目录是否存在"
if [ -d "$PROJECT_PATH" ]; then
    echo "   ✓ 项目存在：$PROJECT_PATH"
else
    echo "   ❌ 项目不存在！"
    exit 1
fi
echo ""

# 2. 检查关键文件
echo "✅ 检查 2: 关键文件是否完整"
FILES=(
    "src/main_fixed.py"
    "src/utils_fixed.py"
    "CODE_REVIEW.md"
    "FIX_SUMMARY.md"
    "FINAL_REPORT.md"
    "test_fixed.py"
    ".env.example"
    ".gitignore"
)

for file in "${FILES[@]}"; do
    if [ -f "$PROJECT_PATH/$file" ]; then
        echo "   ✓ $file"
    else
        echo "   ❌ 缺少：$file"
    fi
done
echo ""

# 3. 检查 Git 状态
echo "✅ 检查 3: Git 提交状态"
cd "$WORKSPACE_PATH"
if git log --oneline -1 | grep -q "expense-tracker"; then
    echo "   ✓ 已提交到 Git"
    echo "   最新提交:"
    git log --oneline -1 | sed 's/^/      /'
else
    echo "   ❌ 未提交或提交失败"
fi
echo ""

# 4. 运行测试
echo "✅ 检查 4: 运行单元测试"
cd "$PROJECT_PATH"
if python3 test_fixed.py > /dev/null 2>&1; then
    echo "   ✓ 所有测试通过"
else
    echo "   ❌ 测试失败"
fi
echo ""

# 5. 查看文件统计
echo "✅ 检查 5: 项目文件统计"
echo "   代码文件数：$(find src -name "*.py" | wc -l | tr -d ' ')"
echo "   文档文件数：$(find . -name "*.md" | wc -l | tr -d ' ')"
echo "   配置文件数：$(find . -name "*.json" -o -name ".env*" | wc -l | tr -d ' ')"
echo ""

# 6. 显示访问方式
echo "=================================================="
echo "📍 如何访问项目"
echo "=================================================="
echo ""
echo "终端访问:"
echo "  cd $PROJECT_PATH"
echo ""
echo "Finder 访问:"
echo "  open $PROJECT_PATH"
echo ""
echo "VS Code 访问:"
echo "  code $PROJECT_PATH"
echo ""
echo "Git 查看:"
echo "  cd $WORKSPACE_PATH"
echo "  git log --oneline"
echo ""

echo "=================================================="
echo "✅ 验证完成！"
echo "=================================================="
