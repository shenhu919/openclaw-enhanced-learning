#!/bin/bash
# GitHub登录脚本

echo "=== GitHub登录设置 ==="

# 配置Git
echo "配置Git用户名..."
git config --global user.name "2634473879"
git config --global user.email "2634473879@qq.com"

# 尝试使用GitHub CLI
echo "尝试GitHub CLI登录..."
gh auth login --hostname github.com --with-token << EOF
ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
EOF

# 如果失败，显示手动登录指南
echo "如果GitHub CLI登录失败，请手动操作："
echo ""
echo "GitHub创建仓库步骤："
echo "1. 访问 https://github.com/new"
echo "2. 仓库名称: openclaw-enhanced-learning"
echo "3. 描述: Enhanced Learning Skill for OpenClaw - mimics Hermes Agent's learning loop"
echo "4. Visibility: Public"
echo "5. 点击Create repository"
echo ""
echo "上传命令："
echo "cd /tmp/openclaw-enhanced-learning"
echo "git remote add origin https://github.com/2634473879/openclaw-enhanced-learning.git"
echo "git branch -M main"
echo "git push -u origin main"
echo ""
echo "可能需要输入用户名和密码："
echo "用户名: 2634473879"
echo "密码: shenhu1971312003219"