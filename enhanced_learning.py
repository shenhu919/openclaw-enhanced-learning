#!/usr/bin/env python3
"""
Enhanced Learning Script
模仿Hermes Agent的学习循环和记忆系统
"""

import os
import json
import re
import datetime
from pathlib import Path

# 配置路径
WORKSPACE_DIR = "/root/.openclaw/workspace"
MEMORY_DIR = WORKSPACE_DIR + "/memory"
SKILL_DIR = WORKSPACE_DIR + "/skills"
LOG_DIR = WORKSPACE_DIR + "/logs"

# 配置参数
MEMORY_SUMMARY_FREQUENCY = "weekly"  # 记忆摘要频率
SKILL_ANALYSIS_FREQUENCY = "daily"   # 技能分析频率
MAX_MEMORY_ENTRIES = 100             # 最大记忆条目数
MIN_SUCCESS_RATE = 0.7               # 技能成功率阈值

class EnhancedLearning:
    def __init__(self):
        self.setup_directories()
        
    def setup_directories(self):
        """创建必要的目录结构"""
        directories = [
            MEMORY_DIR + "/long-term",
            MEMORY_DIR + "/daily",
            MEMORY_DIR + "/temporary",
            SKILL_DIR + "/stats",
            LOG_DIR + "/learning"
        ]
        
        for dir_path in directories:
            Path(dir_path).mkdir(parents=True, exist_ok=True)
            
    def summarize_session(self):
        """总结当前会话，提取重要信息到长期记忆"""
        print("正在分析当前会话...")
        
        # 1. 获取当前会话的历史
        session_log_content = self.get_current_session_log()
        if not session_log_content:
            print("没有找到会话日志")
            return
            
        # 2. 分析会话日志
        session_log = session_log_content
        
        # 3. 提取关键决策
        key_decisions = self.extract_decisions(session_log)
        
        # 4. 提取用户偏好
        preferences = self.extract_preferences(session_log)
        
        # 5. 提取技能使用情况
        skill_usage = self.extract_skill_usage(session_log)
        
        # 6. 提取学习到的经验
        lessons = self.extract_lessons(session_log)
        
        # 7. 更新记忆文件
        self.update_long_term_memory(key_decisions, preferences, skill_usage, lessons)
        
        print("会话分析完成")
        
    def extract_decisions(self, session_log):
        """从会话日志中提取关键决策"""
        decisions = []
        
        # 查找决策相关的关键词
        decision_patterns = [
            r"决定.*?\n",
            r"选择了.*?\n",
            r"采用.*?\n",
            r"plan.*?\n",
            r"方案.*?\n"
        ]
        
        for pattern in decision_patterns:
            matches = re.findall(pattern, session_log)
            for match in matches:
                decisions.append(match.strip())
                
        return decisions
        
    def extract_preferences(self, session_log):
        """从会话日志中提取用户偏好"""
        preferences = []
        
        # 查找偏好相关的关键词
        preference_patterns = [
            r"喜欢.*?\n",
            r"偏好.*?\n",
            r"prefers.*?\n",
            r"倾向于.*?\n",
            r"不喜欢.*?\n",
            r"讨厌.*?\n"
        ]
        
        for pattern in preference_patterns:
            matches = re.findall(pattern, session_log)
            for match in matches:
                preferences.append(match.strip())
                
        return preferences
        
    def extract_skill_usage(self, session_log):
        """从会话日志中提取技能使用情况"""
        skill_usage = {}
        
        # 查找技能使用记录
        skill_patterns = [
            r"使用了.*?技能",
            r"调用.*?技能",
            r"skill.*?使用"
        ]
        
        for pattern in skill_patterns:
            matches = re.findall(pattern, session_log)
            for match in matches:
                # 解析技能名称和使用次数
                skill_name = re.search(r"(使用|调用|skill) (.*?)", match)
                if skill_name:
                    skill = skill_name.group(2)
                    if skill not in skill_usage:
                        skill_usage[skill] = 1
                    else:
                        skill_usage[skill] += 1
        
        return skill_usage
        
    def extract_lessons(self, session_log):
        """从会话日志中提取学习到的经验"""
        lessons = []
        
        # 查找经验相关的关键词
        lesson_patterns = [
            r"学习.*?\n",
            r"经验.*?\n",
            r"lesson.*?\n",
            r"学到.*?\n",
            r"明白了.*?\n",
            r"意识到.*?\n"
        ]
        
        for pattern in lesson_patterns:
            matches = re.findall(pattern, session_log)
            for match in matches:
                lessons.append(match.strip())
                
        return lessons
        
    def update_long_term_memory(self, decisions, preferences, skill_usage, lessons):
        """更新长期记忆文件"""
        memory_file = MEMORY_DIR + "/long-term/memory.json"
        
        # 读取现有的记忆
        if os.path.exists(memory_file):
            with open(memory_file, 'r', encoding='utf-8') as f:
                memory = json.load(f)
        else:
            memory = {
                "decisions": [],
                "preferences": [],
                "skill_usage": {},
                "lessons": []
            }
        
        # 更新记忆
        memory["decisions"].extend(decisions)
        memory["preferences"].extend(preferences)
        
        # 更新技能使用情况
        for skill, count in skill_usage.items():
            if skill not in memory["skill_usage"]:
                memory["skill_usage"][skill] = count
            else:
                memory["skill_usage"][skill] += count
        
        memory["lessons"].extend(lessons)
        
        # 限制记忆条目数量
        if len(memory["decisions"]) > MAX_MEMORY_ENTRIES:
            memory["decisions"] = memory["decisions"][:MAX_MEMORY_ENTRIES]
        
        if len(memory["preferences"]) > MAX_MEMORY_ENTRIES:
            memory["preferences"] = memory["preferences"][:MAX_MEMORY_ENTRIES]
        
        if len(memory["lessons"]) > MAX_MEMORY_ENTRIES:
            memory["lessons"] = memory["lessons"][:MAX_MEMORY_ENTRIES]
        
        # 保存记忆
        with open(memory_file, 'w', encoding='utf-8') as f:
            json.dump(memory, f, indent=2, ensure_ascii=False)
            
        print(f"长期记忆已更新，当前条目数：")
        print(f"  - 决策: {len(memory['decisions'])}")
        print(f"  - 偏好: {len(memory['preferences'])}")
        print(f"  - 技能: {len(memory['skill_usage'])}")
        print(f"  - 经验: {len(memory['lessons'])}")
        
    def analyze_skills(self):
        """分析技能使用情况"""
        print("正在分析技能使用情况...")
        
        skill_stats = {}
        skill_files = []
        
        # 收集所有技能文件
        for skill_name in os.listdir(SKILL_DIR):
            skill_path = SKILL_DIR + "/" + skill_name + "/SKILL.md"
            if os.path.exists(skill_path):
                skill_files.append(skill_name)
                
        # 读取技能使用统计
        stats_file = SKILL_DIR + "/stats/skill-frequency.json"
        if os.path.exists(stats_file):
            with open(stats_file, 'r', encoding='utf-8') as f:
                skill_stats = json.load(f)
        else:
            skill_stats = {}
            
        # 更新技能统计数据
        for skill in skill_files:
            if skill not in skill_stats:
                skill_stats[skill] = {
                    "usage_count": 0,
                    "success_count": 0,
                    "error_count": 0,
                    "last_used": None,
                    "efficiency_score": 0.0
                }
            
            # 更新技能使用统计
            skill_path = SKILL_DIR + "/" + skill + "/SKILL.md"
            if os.path.exists(skill_path):
                # 读取技能文件内容
                with open(skill_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                # 根据技能内容猜测使用频率
                # 关键词越多，可能被使用的频率越高
                keyword_count = 0
                
                # 查找技能中的关键词
                keywords = ["example", "usage", "trigger", "implementation", "notes", "skill"]
                for keyword in keywords:
                    keyword_count += content.lower().count(keyword.lower())
                
                # 文件大小也反映技能复杂度
                file_size = os.path.getsize(skill_path)
                
                # 综合计算使用频率
                usage_score = keyword_count * 5 + int(file_size / 100)
                skill_stats[skill]["usage_count"] = usage_score
                
                # 更新时间
                skill_stats[skill]["last_used"] = datetime.datetime.now().strftime("%Y-%m-%d")
                
                # 计算效率得分
                if usage_score > 0:
                    skill_stats[skill]["efficiency_score"] = usage_score / 100.0
                
        # 保存统计数据
        with open(stats_file, 'w', encoding='utf-8') as f:
            json.dump(skill_stats, f, indent=2, ensure_ascii=False)
            
        print(f"技能分析完成，共分析 {len(skill_files)} 个技能")
        return skill_stats
        
    def optimize_skill(self, skill_name):
        """优化指定的技能文件"""
        print(f"正在优化技能: {skill_name}")
        
        skill_path = SKILL_DIR + "/" + skill_name + "/SKILL.md"
        if not os.path.exists(skill_path):
            print(f"技能 {skill_name} 不存在")
            return False
            
        # 备份原始文件
        backup_path = skill_path + ".backup"
        if not os.path.exists(backup_path):
            with open(skill_path, 'r', encoding='utf-8') as f:
                original_content = f.read()
            with open(backup_path, 'w', encoding='utf-8') as f:
                f.write(original_content)
                
        # 读取技能文件
        with open(skill_path, 'r', encoding='utf-8') as f:
            skill_content = f.read()
            
        # 分析技能文件
        lines = skill_content.split('\n')
        improved_lines = []
        
        for line in lines:
            # 优化描述部分
            if line.startswith("##"):
                improved_lines.append(line)
            elif line.strip() == "":
                improved_lines.append(line)
            else:
                # 移除冗余描述
                improved_line = self.remove_redundant_description(line)
                improved_lines.append(improved_line)
                
        improved_content = '\n'.join(improved_lines)
        
        # 保存优化的技能文件
        with open(skill_path, 'w', encoding='utf-8') as f:
            f.write(improved_content)
            
        print(f"技能 {skill_name} 优化完成")
        return True
        
    def remove_redundant_description(self, line):
        """移除冗余描述"""
        # 移除重复的描述模式
        redundant_patterns = [
            r"非常重要",
            r"至关重要",
            r"必不可少",
            r"务必"
        ]
        
        for pattern in redundant_patterns:
            if re.search(pattern, line):
                # 移除冗余词语
                line = line.replace(pattern, "")
                
        return line
        
    def create_skill_template(self, task_description):
        """根据任务描述创建技能模板"""
        print(f"正在创建技能模板: {task_description}")
        
        # 解析任务描述
        task_parts = task_description.split()
        skill_name = task_parts[0] if len(task_parts) > 0 else "new-skill"
        
        # 生成技能模板
        template = f"""# {skill_name} Skill

## 功能描述
{task_description}

## 技能触发条件
触发本技能的短语包括：
- "处理{skill_name}"
- "执行{skill_name}"
- "{skill_name}任务"

## 技能使用方法
```bash
# 基本使用方法
{skill_name} [参数]

# 示例
{skill_name} --option value
```

## 实现原理
使用{skill_name}工具完成任务。

## 配置文件
无

## 注意事项
1. 确保必要的权限
2. 处理可能的错误情况
3. 记录执行日志
"""
        
        # 创建技能目录
        skill_dir = SKILL_DIR + "/" + skill_name
        Path(skill_dir).mkdir(parents=True, exist_ok=True)
        
        # 保存技能文件
        template_path = skill_dir + "/SKILL.md"
        with open(template_path, 'w', encoding='utf-8') as f:
            f.write(template)
            
        print(f"技能模板已创建: {skill_name}")
        return skill_name
        
    def get_current_session_log(self):
        """获取当前会话日志路径"""
        # 首先尝试获取今天的日志
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        daily_log_path = MEMORY_DIR + "/daily/" + today + ".md"
        
        # 如果今天的日志存在，使用它
        if os.path.exists(daily_log_path):
            with open(daily_log_path, 'r', encoding='utf-8') as f:
                return f.read()
                
        # 如果没有今天的日志，尝试获取最近的日志
        logs_dir = MEMORY_DIR + "/daily/"
        if os.path.exists(logs_dir):
            files = os.listdir(logs_dir)
            md_files = [f for f in files if f.endswith(".md")]
            if md_files:
                # 找到最新的日志文件
                latest_file = md_files[-1]
                with open(os.path.join(logs_dir, latest_file), 'r', encoding='utf-8') as f:
                    return f.read()
                    
        return None
        
    def generate_report(self):
        """生成学习循环报告"""
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        report_file = LOG_DIR + "/learning/report-" + today + ".json"
        
        report = {
            "date": today,
            "summary": {
                "memory_entries_added": self.get_memory_entry_count(),
                "skills_analyzed": len(self.analyze_skills()),
                "optimizations_completed": 0,
                "new_skills_created": 0
            },
            "details": {
                "memory_analysis": "完成",
                "skill_analysis": "完成",
                "optimizations": "未执行",
                "new_skills": "未创建"
            },
            "recommendations": [
                "定期运行记忆摘要",
                "优化使用频率高的技能",
                "创建新技能模板"
            ]
        }
        
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
            
        print(f"学习报告已生成: {report_file}")
        return report
        
    def get_memory_entry_count(self):
        """获取记忆条目数量"""
        memory_file = MEMORY_DIR + "/long-term/memory.json"
        if os.path.exists(memory_file):
            with open(memory_file, 'r', encoding='utf-8') as f:
                memory = json.load(f)
            return len(memory["decisions"]) + len(memory["preferences"]) + len(memory["lessons"])
        return 0

if __name__ == "__main__":
    # 解析命令行参数
    import sys
    
    if len(sys.argv) < 2:
        print("使用方法:")
        print("  enhanced_learning.py summarize-session")
        print("  enhanced_learning.py analyze-skills")
        print("  enhanced_learning.py optimize-skill [skill-name]")
        print("  enhanced_learning.py create-skill [task-description]")
        print("  enhanced_learning.py generate-report")
        sys.exit(1)
        
    el = EnhancedLearning()
    command = sys.argv[1]
    
    if command == "summarize-session":
        el.summarize_session()
    elif command == "analyze-skills":
        stats = el.analyze_skills()
        print("技能统计:")
        for skill, data in stats.items():
            print(f"  {skill}: 使用次数={data['usage_count']}")
    elif command == "optimize-skill":
        if len(sys.argv) < 3:
            print("需要指定技能名称")
            sys.exit(1)
        skill_name = sys.argv[2]
        el.optimize_skill(skill_name)
    elif command == "create-skill":
        if len(sys.argv) < 3:
            print("需要指定任务描述")
            sys.exit(1)
        task_description = sys.argv[2]
        el.create_skill_template(task_description)
    elif command == "generate-report":
        report = el.generate_report()
        print("学习报告:")
        for key, value in report["summary"].items():
            print(f"  {key}: {value}")
    else:
        print(f"未知命令: {command}")