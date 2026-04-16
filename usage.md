# Enhanced Learning 使用说明

## 快速开始

### 1. 设置目录结构
```bash
python3 enhanced_learning.py
```
这会创建必要的目录结构：
- /root/.openclaw/workspace/memory/long-term/
- /root/.openclaw/workspace/memory/daily/
- /root/.openclaw/workspace/memory/temporary/
- /root/.openclaw/workspace/skills/stats/
- /root/.openclaw/workspace/logs/learning/

### 2. 运行会话摘要
```bash
python3 enhanced_learning.py summarize-session
```
这将会分析当前会话历史，提取：
- 关键决策
- 用户偏好
- 技能使用情况
- 学习到的经验

并保存到长期记忆中。

### 3. 分析技能使用情况
```bash
python3 enhanced_learning.py analyze-skills
```
这将会统计所有技能的使用频率、成功率等数据，并保存到技能统计文件中。

### 4. 优化技能
```bash
python3 enhanced_learning.py optimize-skill [skill-name]
```
这将会优化指定的技能文件：
- 移除冗余描述
- 改进技能结构
- 增加示例和使用说明

### 5. 创建新技能
```bash
python3 enhanced_learning.py create-skill "任务描述"
```
这将会根据任务描述创建一个新的技能模板。

### 6. 生成报告
```bash
python3 enhanced_learning.py generate-report
```
这将会生成学习循环报告，包含：
- 新增的记忆条目数量
- 分析的技能数量
- 完成的优化数量
- 创建的新技能数量

## 配置说明

### 配置文件：config.json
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

### 配置选项
- **memory_summary_frequency**: 记忆摘要频率（daily/weekly/monthly）
- **skill_analysis_frequency**: 技能分析频率
- **learning_loop_enabled**: 是否启用学习循环
- **max_memory_entries**: 每个记忆类型最大条目数
- **min_success_rate**: 技能成功率阈值
- **auto_skill_creation**: 是否自动创建技能

## 集成到OpenClaw

### 1. HEARTBEAT.md 集成
在HEARTBEAT.md中添加定时任务：

```
# Enhanced Learning定时任务
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py summarize-session
```

### 2. SKILL.md 集成
```markdown
## Enhanced Learning集成
- 学习循环：可以从经验中创建技能并自我改进
- 三层记忆系统：长期记忆、日常记忆、临时记忆
- 技能优化：根据使用情况优化技能文件
```

### 3. 作为OpenClaw的技能调用
```bash
# 通过OpenClaw调用Enhanced Learning功能
python3 /root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py summarize-session
```

## 实际用例

### 用例1：记忆优化
1. 定期运行会话摘要
2. 提取重要决策到长期记忆
3. 清理无关信息

### 用例2：技能改进
1. 分析技能使用统计
2. 识别低成功率技能
3. 优化技能文件

### 用例3：自动技能创建
1. 识别重复任务模式
2. 生成技能模板
3. 创建新的SKILL.md文件

## 与Hermes Agent的功能对比

### 实现的功能
- ✅ **三层记忆系统**：长期记忆、日常记忆、临时记忆
- ✅ **记忆摘要**：定期总结会话历史
- ✅ **技能统计**：记录技能使用情况
- ✅ **技能优化**：改进技能文件
- ✅ **技能创建**：自动创建新技能模板
- ✅ **报告生成**：生成学习循环报告

### 尚未实现的功能（未来计划）
- ❌ **内置学习循环**：Hermes Agent的动态技能创建
- ❌ **FTS5跨会话记忆**：Hermes的LLM摘要
- ❌ **Honcho用户建模**：Hermes的用户模型系统
- ❌ **自动技能改进**：Hermes的技能自我改进

## 测试和验证

### 测试脚本
```bash
python3 test.py
```
这将会测试所有功能：
1. 目录结构
2. 会话摘要
3. 技能分析
4. 技能创建
5. 报告生成

### 验证步骤
1. 运行测试脚本
2. 检查目录结构
3. 验证记忆文件
4. 检查技能统计
5. 查看学习报告

## 常见问题

### 问题1：找不到会话日志
解决方案：
- 检查目录 /root/.openclaw/agents/main/sessions/
- 确保有最新的会话文件
- 更新路径设置

### 问题2：技能统计不准确
解决方案：
- 检查技能文件路径
- 验证SKILL.md文件格式
- 调整分析算法

### 问题3：记忆条目过多
解决方案：
- 调整max_memory_entries配置
- 定期清理记忆文件
- 优化摘要算法

## 下一步计划

### 短期目标
1. **测试基本功能**：确保所有功能正常工作
2. **集成HEARTBEAT**：添加到HEARTBEAT.md定时任务
3. **优化算法**：改进记忆摘要和技能分析

### 中期目标
1. **实现学习循环**：增加动态技能创建
2. **增强记忆系统**：增加LLM摘要功能
3. **技能自动改进**：根据使用情况自动优化

### 长期目标
1. **Hermes Agent兼容**：支持Hermes格式记忆导入
2. **跨平台支持**：兼容Hermes Agent的学习循环
3. **社区技能分享**：支持agentskills.io技能标准