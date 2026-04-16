#!/usr/bin/env python3
"""
跨会话记忆管理
Hermes Agent的FTS5跨会话记忆系统模仿实现
"""

import os
import json
import datetime
import sqlite3

class CrossSessionMemory:
    def __init__(self):
        self.db_path = "/root/.openclaw/workspace/memory/memory.db"
        self.setup_database()
        
    def setup_database(self):
        """设置数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 创建记忆表
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS memory_entries (
            id INTEGER PRIMARY KEY,
            session_id TEXT,
            timestamp TEXT,
            category TEXT,
            content TEXT,
            importance INTEGER,
            relevance_score INTEGER,
            tags TEXT
        )
        """)
        
        # 创建FTS5虚拟表用于全文搜索
        cursor.execute("""
        CREATE VIRTUAL TABLE IF NOT EXISTS memory_fts USING fts5(
            id, 
            session_id, 
            timestamp,
            category,
            content,
            importance,
            relevance_score,
            tags
        )
        """)
        
        conn.commit()
        conn.close()
        
    def add_memory_entry(self, session_id, category, content, importance, tags):
        """添加记忆条目"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        timestamp = datetime.datetime.now().isoformat()
        
        # 插入记忆条目
        cursor.execute("""
        INSERT INTO memory_entries 
        (session_id, timestamp, category, content, importance, relevance_score, tags) 
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (session_id, timestamp, category, content, importance, 0, ','.join(tags)))
        
        # 插入FTS5索引
        cursor.execute("""
        INSERT INTO memory_fts 
        (id, session_id, timestamp, category, content, importance, relevance_score, tags) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (cursor.lastrowid, session_id, timestamp, category, content, importance, 0, ','.join(tags)))
        
        conn.commit()
        conn.close()
        
        return cursor.lastrowid
        
    def search_memory(self, query, categories=None):
        """搜索记忆"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 构建查询条件
        sql_query = "SELECT * FROM memory_fts WHERE content MATCH ?"
        
        if categories:
            sql_query += f" AND category IN ({','.join([f'\"{c}\"' for c in categories])})"
            
        # 执行搜索
        cursor.execute(sql_query, (query,))
        
        results = cursor.fetchall()
        conn.close()
        
        return results
        
    def categorize_memory(self, content):
        """记忆分类"""
        categories = {
            "decision": ["决定", "决策", "选择", "priority", "first", "关键"],
            "preference": ["喜欢", "偏好", "prefers", "习惯", "倾向", "偏向"],
            "skill": ["技能", "skill", "工具", "使用", "执行", "操作"],
            "lesson": ["学习", "经验", "教训", "improvement", "优化", "改进"],
            "task": ["任务", "task", "project", "项目", "完成", "操作"],
            "code": ["代码", "编程", "开发", "script", "function", "method"],
            "documentation": ["文档", "说明", "记录", "文档", "注释", "comment"]
        }
        
        for category, keywords in categories.items():
            for keyword in keywords:
                if keyword in content.lower():
                    return category
                    
        return "general"
        
    def calculate_relevance_score(self, memory_entry):
        """计算相关性分数"""
        # 基于重要性
        importance_score = memory_entry["importance"] * 10
        
        # 基于时间（新记忆有更高分数）
        timestamp = datetime.datetime.fromisoformat(memory_entry["timestamp"])
        now = datetime.datetime.now()
        days_difference = (now - timestamp).days
        
        # 越新的记忆分数越高
        time_score = max(100 - days_difference, 0)
        
        # 基于分类（某些分类分数更高）
        category_score = {
            "decision": 20,
            "preference": 15,
            "skill": 25,
            "lesson": 20,
            "task": 10,
            "code": 15,
            "documentation": 5,
            "general": 5
        }.get(memory_entry["category"], 5)
        
        total_score = importance_score + time_score + category_score
        
        return total_score
        
    def update_relevance_scores(self):
        """更新相关性分数"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 获取所有记忆条目
        cursor.execute("SELECT * FROM memory_entries")
        entries = cursor.fetchall()
        
        # 计算新的相关性分数
        for entry in entries:
            entry_dict = {
                "id": entry[0],
                "session_id": entry[1],
                "timestamp": entry[2],
                "category": entry[3],
                "content": entry[4],
                "importance": entry[5]
            }
            
            relevance_score = self.calculate_relevance_score(entry_dict)
            
            # 更新相关性分数
            cursor.execute("UPDATE memory_entries SET relevance_score = ? WHERE id = ?", 
                          (relevance_score, entry_dict["id"]))
            
            cursor.execute("UPDATE memory_fts SET relevance_score = ? WHERE id = ?", 
                          (relevance_score, entry_dict["id"]))
            
        conn.commit()
        conn.close()
        
        print(f"更新了{len(entries)}个记忆条目的相关性分数")
        
    def get_related_memory(self, current_session_content):
        """获取相关记忆"""
        # 从当前会话内容提取关键词
        keywords = self.extract_keywords(current_session_content)
        
        # 搜索相关记忆
        related_memory = []
        
        for keyword in keywords:
            results = self.search_memory(keyword)
            for result in results:
                # 过滤相关性分数高的记忆
                if result[6] >= 50:  # 相关性分数阈值
                    memory_entry = {
                        "id": result[0],
                        "session_id": result[1],
                        "timestamp": result[2],
                        "category": result[3],
                        "content": result[4],
                        "importance": result[5],
                        "relevance_score": result[6],
                        "tags": result[7].split(',')
                    }
                    related_memory.append(memory_entry)
                    
        # 按相关性分数排序
        related_memory.sort(key=lambda x: x["relevance_score"], reverse=True)
        
        return related_memory
        
    def extract_keywords(self, content):
        """提取关键词"""
        # 提取显著词
        words = content.lower().split()
        
        # 过滤短词
        keywords = []
        for word in words:
            if len(word) >= 4 and word not in ["and", "the", "is", "was", "this", "that"]:
                keywords.append(word)
                
        return keywords
        
    def summarize_cross_session(self):
        """跨会话记忆摘要"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 获取高相关性分数的记忆条目
        cursor.execute("SELECT * FROM memory_fts WHERE relevance_score >= 80 ORDER BY relevance_score DESC LIMIT 20")
        entries = cursor.fetchall()
        
        summary = {
            "timestamp": datetime.datetime.now().isoformat(),
            "important_decisions": [],
            "user_preferences": [],
            "key_skills": [],
            "valuable_lessons": [],
            "cross_session_insights": []
        }
        
        for entry in entries:
            category = entry[3]
            content = entry[4]
            
            if category == "decision":
                summary["important_decisions"].append(content)
            elif category == "preference":
                summary["user_preferences"].append(content)
            elif category == "skill":
                summary["key_skills"].append(content)
            elif category == "lesson":
                summary["valuable_lessons"].append(content)
                
        # 生成跨会话洞察
        summary["cross_session_insights"] = self.generate_cross_session_insights(entries)
        
        conn.close()
        
        # 保存摘要
        summary_file = "/root/.openclaw/workspace/memory/long-term/cross_session_summary.json"
        with open(summary_file, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2)
            
        return summary
        
    def generate_cross_session_insights(self, entries):
        """生成跨会话洞察"""
        insights = []
        
        # 按会话分组记忆条目
        session_groups = {}
        for entry in entries:
            session_id = entry[1]
            if session_id not in session_groups:
                session_groups[session_id] = []
            session_groups[session_id].append(entry)
            
        # 分析每个会话的主题
        for session_id, session_entries in session_groups.items():
            session_topics = []
            
            # 提取会话主题关键词
            keywords = []
            for entry in session_entries:
                content_words = entry[4].lower().split()
                for word in content_words:
                    if len(word) >= 4:
                        keywords.append(word)
                        
            # 找到高频关键词
            keyword_counts = {}
            for word in keywords:
                keyword_counts[word] = keyword_counts.get(word, 0) + 1
                
            # 选择高频关键词作为主题
            top_keywords = sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True)[:3]
            
            session_topics = [word for word, count in top_keywords if count >= 2]
            
            if session_topics:
                insights.append(f"会话{session_id}: 主要讨论{session_topics}")
                
        return insights
        
    def run(self):
        """运行跨会话记忆管理"""
        print("正在运行跨会话记忆管理...")
        
        # 更新相关性分数
        self.update_relevance_scores()
        
        # 生成跨会话摘要
        summary = self.summarize_cross_session()
        
        # 输出摘要
        print(f"重要决策: {len(summary['important_decisions'])}个")
        print(f"用户偏好: {len(summary['user_preferences'])}个")
        print(f"关键技能: {len(summary['key_skills'])}个")
        print(f有价值经验: {len(summary['valuable_lessons'])}个")
        print(f"跨会话洞察: {len(summary['cross_session_insights'])}个")
        
        return summary
        
if __name__ == "__main__":
    memory_manager = CrossSessionMemory()
    memory_manager.run()