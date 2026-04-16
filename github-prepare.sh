#!/bin/bash
# GitHub仓库准备脚本

echo "=== GitHub仓库准备 ==="

# 检查文件结构
echo "检查文件结构..."
files_to_include="SKILL.md README.md README_EN.md enhanced_learning.py optimize.py test.py usage.md config.json implementation.md project-documentation.md deploy.sh LICENSE.md"
echo "需要打包的文件:"
for file in $files_to_include; do
    if [ -f "$file" ]; then
        echo "✅ $file"
    else
        echo "❌ $file (不存在)"
    fi
done

# 创建打包目录
echo "创建打包目录..."
mkdir -p /tmp/openclaw-enhanced-learning
rm -rf /tmp/openclaw-enhanced-learning/*

# 复制文件
echo "复制文件..."
for file in $files_to_include; do
    if [ -f "$file" ]; then
        cp "$file" /tmp/openclaw-enhanced-learning/
        echo "✅ 复制 $file"
    fi
done

# 检查最终文件结构
echo "检查打包目录内容..."
ls -la /tmp/openclaw-enhanced-learning/

echo "=== GitHub仓库准备完成 ==="

# 显示GitHub仓库创建建议
echo ""
echo "=== GitHub仓库创建建议 ==="
echo ""
echo "1. 访问 https://github.com/new 创建新仓库"
echo "   仓库名称: openclaw-enhanced-learning"
echo "   描述: Enhanced Learning Skill for OpenClaw - mimics Hermes Agent's learning loop"
echo "   Visibility: Public"
echo ""
echo "2. 初始化仓库:"
echo "   git init"
echo "   git add ."
echo "   git commit -m \"Initial commit: Enhanced Learning Skill for OpenClaw\""
echo "   git branch -M main"
echo "   git remote add origin https://github.com/[你的用户名]/openclaw-enhanced-learning.git"
echo "   git push -u origin main"
echo ""
echo "3. 可选添加GitHub Actions:"
echo "   创建 .github/workflows/test.yml 进行自动化测试"
echo ""
echo "=== GitHub仓库内容清单 ==="
echo ""
echo "📁 核心文件:"
echo "  - SKILL.md                   # OpenClaw技能描述"
echo "  - README.md                  # 中文使用说明"
echo "  - README_EN.md               # 英文README"
echo "  - enhanced_learning.py       # 核心实现脚本"
echo "  - optimize.py                # 技能优化脚本"
echo "  - test.py                    # 测试套件"
echo "  - usage.md                   # 详细使用说明"
echo "  - config.json                # 配置文件"
echo ""
echo "📖 文档:"
echo "  - implementation.md          # 实现计划"
echo "  - project-documentation.md    # 完整项目文档"
echo ""
echo "🚀 部署工具:"
echo "  - deploy.sh                  # 部署脚本"
echo ""
echo "📄 许可证:"
echo "  - LICENSE.md                  # MIT许可证"
echo ""
echo "=== 项目价值 ==="
echo ""
echo "对于OpenClaw社区:"
echo "✅ Hermes功能替代方案：无需安装Hermes即可使用其核心功能"
echo "✅ 解决网络依赖问题：避免SSL连接错误"
echo "✅ 渐进式升级路径：逐步增强，无需全盘迁移"
echo "✅ 中文友好：文档和代码都是中文"
echo ""
echo "对于Hermes社区:"
echo "✅ Hermes理念的实现示例"
echo "✅ 促进技术交流"
echo "✅ 提供中文实现示例"
echo ""
echo "=== 下一步 ==="
echo ""
echo "1. 创建GitHub仓库"
echo "2. 初始化并推送代码"
echo "3. 添加GitHub Actions自动化测试"
echo "4. 发布第一个版本"
echo "5. 向OpenClaw社区和Hermes社区宣传"
echo ""
echo "建议的仓库URL: https://github.com/lingzi-digital-soul/openclaw-enhanced-learning"
echo ""
echo "=== 准备完成 ==="