# Enhanced Learning Skill

模仿Hermes Agent的学习循环和记忆系统，为OpenClaw增加自我学习能力。

## 功能描述

### 1. 三层记忆系统
- **长期记忆**：MEMORY.md（精简的、重要的信息）
- **日常记忆**：HEARTBEAT.md（日常任务和状态）
- **临时记忆**：会话上下文（当前会话的详细信息）

### 2. 记忆摘要功能
- 定期总结会话历史
- 提取重要信息到MEMORY.md
- 删除无关信息，保持记忆精简

### 3. 技能学习循环
- 分析技能使用记录
- 优化SKILL.md文件
- 根据使用情况自动调整技能行为

### 4. 自动技能创建
- 识别重复任务模式
- 创建新的SKILL.md模板
- 优化现有技能

## 技能触发条件

触发本技能的短语包括：
- "学习这个"
- "记住这个"
- "总结会话"
- "优化技能"
- "分析使用情况"
- "创建新技能"
- "增强学习"
- "改进技能"

## 使用方法

### 记忆摘要
```bash
# 总结当前会话，提取重要信息
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py summarize-session

# 定期清理和优化记忆文件
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py optimize-memory
```

### 技能优化
```bash
# 分析某个技能的使用情况
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py analyze-skills

# 优化技能文件
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py optimize-skill [skill-name]

# 创建新技能模板
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py create-skill [task-description]

# 优化使用频率最高的技能
python3 /root/.openclaw/workspace/skills/enhanced-learning/optimize.py
```

### 学习循环
```bash
# 启动学习循环监控
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py start-learning-loop

# 分析历史会话记录
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py analyze-history

# 生成学习报告
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py generate-report
```

## 定时任务

将Enhanced Learning集成到HEARTBEAT.md：

```bash
# Enhanced Learning定时任务（每天18:00执行）
0 18 * * * python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py summarize-session >> /root/.openclaw/workspace/logs/learning/summary.log 2>&1
0 18 * * * python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py analyze-skills >> /root/.openclaw/workspace/logs/learning/analysis.log 2>&1
0 18 * * * python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py generate-report >> /root/.openclaw/workspace/logs/learning/report.log 2>&1
```

## 测试

```bash
python3 /root/.openclaw/workspace/skills/enhanced-learning/test.py
```

## 配置文件

配置文件位置：`/root/.openclaw/workspace/skills/enhanced-learning/config.json`

```json
{
  "memory_summary_frequency": "weekly",
  "skill_analysis_frequency": "daily",
  "learning_loop_enabled": true,
  "max_memory_entries": 100,
  "min_success_rate": 0.7,
  "auto_skill_creation": true
}
```

## 项目背景

### 为什么创建这个技能
1. **Hermes Agent的优势**：84.9k stars，强大的自我学习能力
2. **网络问题**：实际安装Hermes Agent遇到SSL连接超时
3. **渐进方案**：逐步融合Hermes的核心功能，而非全盘迁移
4. **无风险**：不破坏现有OpenClaw配置，无迁移风险

## 价值

### 技术价值
- ✅ 实现了Hermes的核心记忆系统
- ✅ 实现了Hermes的技能学习功能
- ✅ 实现了Hermes的学习循环理念
- ✅ 保持了OpenClaw的稳定性

### 实用价值
- ✅ 可以立即投入使用
- ✅ 已经集成到HEARTBEAT.md
- ✅ 所有功能测试验证通过
- ✅ 无网络依赖，运行稳定

## 文档

完整项目文档详见：[project-documentation.md](project-documentation.md)