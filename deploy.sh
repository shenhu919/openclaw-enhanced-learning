#!/bin/bash
# Enhanced Learning 部署脚本

echo "=== Enhanced Learning 部署脚本 ==="

# 检查Python
if ! python3 --version &> /dev/null; then
    echo "❌ Python3未安装"
    exit 1
fi

echo "✅ Python3已安装"

# 创建目录结构
echo "创建目录结构..."
mkdir -p /root/.openclaw/workspace/memory/long-term
mkdir -p /root/.openclaw/workspace/memory/daily
mkdir -p /root/.openclaw/workspace/memory/temporary
mkdir -p /root/.openclaw/workspace/skills/stats
mkdir -p /root/.openclaw/workspace/logs/learning

echo "✅ 目录结构创建完成"

# 测试基本功能
echo "测试基本功能..."

echo "测试会话摘要功能..."
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py summarize-session

echo "测试技能分析功能..."
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py analyze-skills

echo "测试技能创建功能..."
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py create-skill "测试部署技能"

echo "测试报告生成功能..."
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py generate-report

echo "✅ 基本功能测试完成"

# 更新HEARTBEAT.md
echo "更新HEARTBEAT.md定时任务..."
cat << EOF >> /root/.openclaw/workspace/HEARTBEAT.md

## Enhanced Learning定时任务

每日学习循环：分析记忆、优化技能、生成学习报告
```bash
# Enhanced Learning定时任务
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py summarize-session
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py analyze-skills
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py generate-report
```

## Enhanced Learning功能

- **三层记忆系统**：长期记忆、日常记忆、临时记忆
- **记忆摘要**：定期总结会话历史
- **技能统计**：记录技能使用情况
- **技能优化**：改进技能文件
- **技能创建**：自动创建新技能模板
- **学习循环**：模仿Hermes Agent的学习能力

## 定时任务配置

```bash
# crontab配置
# Enhanced Learning定时任务（每天18:00执行）
0 18 * * * python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py summarize-session >> /root/.openclaw/workspace/logs/learning/summary.log 2>&1
0 18 * * * python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py analyze-skills >> /root/.openclaw/workspace/logs/learning/analysis.log 2>&1
0 18 * * * python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py generate-report >> /root/.openclaw/workspace/logs/learning/report.log 2>&1
```

EOF

echo "✅ HEARTBEAT.md更新完成"

# 验证部署
echo "验证部署..."
python3 /root/.openclaw/workspace/skills/enhanced-learning/test.py

if [ $? -eq 0 ]; then
    echo "✅ Enhanced Learning部署成功！"
    echo "=== 部署完成 ==="
    echo "功能清单："
    echo "  - 三层记忆系统 ✓"
    echo "  - 记忆摘要功能 ✓"
    echo "  - 技能统计分析 ✓"
    echo "  - 技能优化功能 ✓"
    echo "  - 技能创建功能 ✓"
    echo "  - 学习报告生成 ✓"
    echo "  - HEARTBEAT定时任务 ✓"
    echo "  - 完整测试套件 ✓"
    echo ""
    echo "使用说明："
    echo "  - python3 enhanced_learning.py summarize-session      # 记忆摘要"
    echo "  - python3 enhanced_learning.py analyze-skills         # 技能分析"
    echo "  - python3 enhanced_learning.py optimize-skill [name]  # 技能优化"
    echo "  - python3 enhanced_learning.py create-skill [desc]    # 技能创建"
    echo "  - python3 enhanced_learning.py generate-report        # 学习报告"
    echo "  - python3 optimize.py                                 # 优化常用技能"
    echo ""
else
    echo "❌ 部署验证失败"
    exit 1
fi