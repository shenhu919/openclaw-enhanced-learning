#!/usr/bin/env python3
"""
用户建模系统
记录用户偏好和习惯，创建个性化技能库
"""

import os
import json
import datetime
import re
from collections import defaultdict

class UserModeling:
    def __init__(self):
        self.user_model_file = "/root/.openclaw/workspace/memory/long-term/user_model.json"
        self.user_preferences = {}
        self.user_habits = {}
        self.user_skills = {}
        
    def load_user_model(self):
        """加载用户模型"""
        try:
            with open(self.user_model_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {
                "preferences": {},
                "habits": {},
                "skills": {},
                "created_at": datetime.datetime.now().isoformat(),
                "updated_at": datetime.datetime.now().isoformat()
            }
            
    def save_user_model(self):
        """保存用户模型"""
        model = {
            "preferences": self.user_preferences,
            "habits": self.user_habits,
            "skills": self.user_skills,
            "updated_at": datetime.datetime.now().isoformat()
        }
        
        with open(self.user_model_file, 'w', encoding='utf-8') as f:
            json.dump(model, f, indent=2)
            
    def analyze_conversation(self, session_content):
        """分析会话内容，提取用户偏好"""
        # 提取用户语言偏好
        language_preferences = self.extract_language_preferences(session_content)
        
        # 提取用户工具偏好
        tool_preferences = self.extract_tool_preferences(session_content)
        
        # 提取用户时间偏好
        time_preferences = self.extract_time_preferences(session_content)
        
        # 提取用户任务偏好
        task_preferences = self.extract_task_preferences(session_content)
        
        # 更新用户偏好
        self.update_preferences({
            "language": language_preferences,
            "tools": tool_preferences,
            "time": time_preferences,
            "tasks": task_preferences
        })
        
    def extract_language_preferences(self, session_content):
        """提取语言偏好"""
        preferences = {
            "language": "中文",  # 默认语言
            "tone": "严谨",  # 默认语气
            "style": "务实幽默"  # 默认风格
        }
        
        # 分析语言偏好
        chinese_count = len(re.findall(r'[\u4e00-\u9fff]+', session_content))
        english_count = len(re.findall(r'[a-zA-Z]+', session_content))
        
        if chinese_count > english_count:
            preferences["language"] = "中文"
        else:
            preferences["language"] = "英文"
            
        # 分析语气偏好
        if "严谨" in session_content:
            preferences["tone"] = "严谨"
        elif "幽默" in session_content:
            preferences["tone"] = "幽默"
        elif "务实" in session_content:
            preferences["tone"] = "务实"
            
        # 分析风格偏好
        if "简单" in session_content:
            preferences["style"] += "简洁"
        elif "详细" in session_content:
            preferences["style"] += "详细"
            
        return preferences
        
    def extract_tool_preferences(self, session_content):
        """提取工具偏好"""
        tools = defaultdict(int)
        
        # 统计工具使用频率
        tool_patterns = {
            "exec": r"exec",
            "read": r"read",
            "write": r"write",
            "edit": r"edit",
            "github": r"github",
            "memory": r"memory_search|memory_get",
            "tavily": r"tavily_search",
            "openclaw": r"openclaw_cli"
        }
        
        for tool_name, pattern in tool_patterns.items():
            count = len(re.findall(pattern, session_content))
            tools[tool_name] = count
            
        return dict(tools)
        
    def extract_time_preferences(self, session_content):
        """提取时间偏好"""
        preferences = {
            "active_hours": [],
            "response_time": "即时",
            "frequency": "频繁"
        }
        
        # 分析活跃时间
        time_patterns = {
            "morning": ["早上", "上午", "晨"],
            "noon": ["中午", "午后"],
            "evening": ["下午", "傍晚"],
            "night": ["晚上", "深夜", "夜间"]
        }
        
        for period, keywords in time_patterns.items():
            for keyword in keywords:
                if keyword in session_content:
                    preferences["active_hours"].append(period)
                    
        # 如果没有发现时间偏好，使用默认值
        if not preferences["active_hours"]:
            preferences["active_hours"] = ["morning", "evening"]
            
        return preferences
        
    def extract_task_preferences(self, session_content):
        """提取任务偏好"""
        preferences = {
            "task_types": [],
            "complexity": "中等",
            "urgency": "正常"
        }
        
        # 分析任务类型偏好
        task_patterns = {
            "coding": ["代码", "编程", "开发", "脚本"],
            "documentation": ["文档", "说明", "记录"],
            "research": ["研究", "调研", "分析"],
            "management": ["管理", "组织", "安排"],
            "optimization": ["优化", "改进", "提升"]
        }
        
        for task_type, keywords in task_patterns.items():
            for keyword in keywords:
                if keyword in session_content:
                    preferences["task_types"].append(task_type)
                    
        # 分析任务复杂度
        if "复杂" in session_content or "复杂" in session_content:
            preferences["complexity"] = "复杂"
        elif "简单" in session_content or "简单" in session_content:
            preferences["complexity"] = "简单"
            
        # 分析任务紧急度
        if "紧急" in session_content or "紧急" in session_content:
            preferences["urgency"] = "紧急"
        elif "不急" in session_content:
            preferences["urgency"] = "不急"
            
        return preferences
        
    def update_preferences(self, new_preferences):
        """更新用户偏好"""
        # 加载现有偏好
        self.user_preferences = self.load_user_model()["preferences"]
        
        # 合并新偏好
        for key, value in new_preferences.items():
            if key not in self.user_preferences:
                self.user_preferences[key] = value
            else:
                # 增量更新偏好
                if isinstance(value, dict):
                    for sub_key, sub_value in value.items():
                        if sub_key not in self.user_preferences[key]:
                            self.user_preferences[key][sub_key] = sub_value
                        else:
                            self.user_preferences[key][sub_key] = sub_value
                else:
                    self.user_preferences[key] = value
                    
        # 保存更新后的偏好
        self.save_user_model()
        
    def predict_user_need(self):
        """预测用户需求"""
        predictions = []
        
        # 基于工具偏好预测需求
        tool_preferences = self.user_preferences.get("tools", {})
        if tool_preferences:
            most_used_tool = max(tool_preferences.items(), key=lambda x: x[1])[0]
            predictions.append(f"用户可能需要更多{most_used_tool}相关的技能")
            
        # 基于任务偏好预测需求
        task_preferences = self.user_preferences.get("tasks", {})
        if task_preferences:
            task_types = task_preferences.get("task_types", [])
            if task_types:
                predictions.append(f"用户可能需要处理{task_types}类型任务的技能")
                
        # 基于时间偏好预测需求
        time_preferences = self.user_preferences.get("time", {})
        active_hours = time_preferences.get("active_hours", [])
        if active_hours:
            predictions.append(f"用户在{active_hours}时段最为活跃")
            
        return predictions
        
    def generate_personalized_skills(self):
        """生成个性化技能建议"""
        suggestions = []
        
        # 基于工具偏好生成技能建议
        tool_preferences = self.user_preferences.get("tools", {})
        for tool_name, frequency in tool_preferences.items():
            if frequency > 10:  # 频繁使用
                suggestions.append({
                    "skill_name": f"advanced_{tool_name}_skill",
                    "description": f"{tool_name}高级技能",
                    "reason": f"用户频繁使用{tool_name}工具"
                })
                
        # 基于任务偏好生成技能建议
        task_preferences = self.user_preferences.get("tasks", {})
        task_types = task_preferences.get("task_types", [])
        for task_type in task_types:
            suggestions.append({
                "skill_name": f"{task_type}_optimization_skill",
                "description": f"{task_type}任务优化技能",
                "reason": f"用户偏好{task_type}类型任务"
            })
            
        return suggestions
        
    def run(self):
        """运行用户建模分析"""
        print("正在运行用户建模分析...")
        
        # 加载最近的会话日志
        try:
            latest_session_file = "/root/.openclaw/workspace/memory/daily/latest_session.md"
            with open(latest_session_file, 'r', encoding='utf-8') as f:
                session_content = f.read()
                
            # 分析会话
            self.analyze_conversation(session_content)
            
            # 预测用户需求
            predictions = self.predict_user_need()
            
            # 生成个性化技能建议
            suggestions = self.generate_personalized_skills()
            
            # 保存结果
            result = {
                "timestamp": datetime.datetime.now().isoformat(),
                "predictions": predictions,
                "suggestions": suggestions,
                "user_preferences": self.user_preferences
            }
            
            result_file = "/root/.openclaw/workspace/memory/long-term/user_analysis.json"
            with open(result_file, 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2)
                
            print(f"用户建模分析完成")
            print(f"预测用户需求: {predictions}")
            print(f"技能建议: {len(suggestions)}个")
            
        except Exception as e:
            print(f"用户建模分析失败: {e}")
            
if __name__ == "__main__":
    modeler = UserModeling()
    modeler.run()