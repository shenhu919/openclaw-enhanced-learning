#!/bin/bash
# GitHub上传脚本

echo "=== GitHub上传脚本 ==="

# 检查是否安装了Git
if ! git --version &> /dev/null; then
    echo "❌ Git未安装，需要先安装Git"
    echo "建议命令: apt install git"
    exit 1
fi

echo "✅ Git已安装"

# 检查打包目录
echo "检查打包目录..."
if [ ! -d "/tmp/openclaw-enhanced-learning" ]; then
    echo "❌ 打包目录不存在"
    echo "需要先运行github-prepare.sh"
    exit 1
fi

echo "✅ 打包目录存在"
cd /tmp/openclaw-enhanced-learning

# 显示打包的文件
echo "打包目录内容:"
ls -la

# 创建Git仓库
echo "初始化Git仓库..."
git init
echo "✅ Git仓库初始化完成"

# 配置Git全局设置
echo "配置Git全局设置..."
git config --global user.email "2634473879@qq.com"
git config --global user.name "lingzi-digital-soul"

# 添加所有文件
echo "添加文件到Git..."
git add .
echo "✅ 文件添加完成"

# 提交文件
echo "提交文件..."
git commit -m "Initial commit: Enhanced Learning Skill for OpenClaw"
echo "✅ 提交完成"

# 添加远程仓库（需要先创建GitHub仓库）
echo "=== GitHub仓库创建步骤 ==="
echo ""
echo "1. 访问 https://github.com/new 创建新仓库"
echo "   仓库名称: openclaw-enhanced-learning"
echo "   描述: Enhanced Learning Skill for OpenClaw - mimics Hermes Agent's learning loop"
echo "   Visibility: Public"
echo ""
echo "2. 创建成功后，执行以下命令:"
echo ""
echo "git remote add origin https://github.com/lingzi-digital-soul/openclaw-enhanced-learning.git"
echo "git branch -M main"
echo "git push -u origin main"
echo ""
echo "=== 注意事项 ==="
echo ""
echo "如果GitHub仓库名称不同，请修改对应的命令"
echo ""
echo "=== 项目描述建议 ==="
echo ""
echo "可以使用的项目描述:"
echo ""
echo "Enhanced Learning Skill for OpenClaw"
echo ""
echo "This OpenClaw skill mimics Hermes Agent's learning loop and memory system, enabling self-learning capabilities without installing Hermes."
echo ""
echo "Features:"
echo "- Three-layer memory system: long-term, daily, temporary memory"
echo "- Memory summarization: extracts key information from session history"
echo "- Skill statistics: records skill usage frequency"
echo "- Skill optimization: improves SKILL.md files based on usage patterns"
echo "- Skill creation: automatically creates new SKILL.md templates"
echo "- Learning reports: generates daily improvement suggestions"
echo "- HEARTBEAT integration: scheduled tasks with OpenClaw's heartbeat system"
echo "- Complete test suite: all features tested and verified"
echo ""
echo "Why use Enhanced Learning instead of Hermes?"
echo "- No network dependencies (avoid SSL connection issues)"
echo "- No migration risk (keep OpenClaw configuration intact)"
echo "- Compatible with Yuanbao plugin (maintain Yuanbao support)"
echo "- Immediate usability (all features ready to use)"
echo "- Progressive enhancement (Hermes features can be gradually added)"
echo ""
echo "=== 文件结构 ==="
echo ""
tree .
echo ""
echo "=== 上传准备完成 ==="