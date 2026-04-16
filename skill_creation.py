#!/usr/bin/env python3
"""
智能技能创建模块
根据任务历史识别模式，自动生成技能模板
"""

import os
import json
import re
import datetime
from collections import defaultdict

class SkillCreator:
    def __init__(self):
        self.task_history_file = "/root/.openclaw/workspace/task_history.json"
        self.skill_patterns = defaultdict(list)
        
    def load_task_history(self):
        """加载任务历史记录"""
        try:
            with open(self.task_history_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
            
    def analyze_task_patterns(self):
        """分析任务历史，识别重复模式"""
        task_history = self.load_task_history()
        
        # 按任务类型分组
        task_types = defaultdict(list)
        
        for task in task_history:
            task_content = task.get('content', '')
            task_type = self.classify_task(task_content)
            task_types[task_type].append(task)
            
        # 识别重复模式
        patterns = []
        
        for task_type, tasks in task_types.items():
            if len(tasks) >= 3:  # 至少有3个相同类型的任务
                pattern = self.extract_pattern(tasks)
                patterns.append(pattern)
                
        return patterns
        
    def classify_task(self, task_content):
        """根据任务内容分类任务类型"""
        # 基础分类规则
        if "github" in task_content.lower():
            return "github"
        elif "file" in task_content.lower():
            return "file_operation"
        elif "git" in task_content.lower():
            return "git"
        elif "exec" in task_content.lower():
            return "command"
        elif "read" in task_content.lower():
            return "read_file"
        elif "write" in task_content.lower():
            return "write_file"
        elif "memory" in task_content.lower():
            return "memory_operation"
        elif "search" in task_content.lower():
            return "search"
        else:
            return "general"
            
    def extract_pattern(self, tasks):
        """从多个任务中提取模式"""
        if len(tasks) == 0:
            return None
            
        # 提取共同的工具调用模式
        common_tools = set()
        common_patterns = []
        
        for task in tasks:
            if 'tools' in task:
                common_tools.update(task['tools'])
                
        # 提取任务描述模式
        descriptions = [task.get('description', task.get('content', '')) for task in tasks]
        
        pattern = {
            "task_type": self.classify_task(tasks[0].get('content', '')),
            "common_tools": list(common_tools),
            "description_pattern": self.find_description_pattern(descriptions),
            "frequency": len(tasks),
            "first_date": tasks[0].get('timestamp', datetime.datetime.now().isoformat()),
            "last_date": tasks[-1].get('timestamp', datetime.datetime.now().isoformat())
        }
        
        return pattern
        
    def find_description_pattern(self, descriptions):
        """查找描述模式"""
        # 简单的关键词提取
        keywords = set()
        
        for desc in descriptions:
            words = desc.lower().split()
            for word in words:
                if len(word) > 3:  # 只考虑较长的词
                    keywords.add(word)
                    
        return list(keywords)
        
    def generate_skill_template(self, pattern):
        """根据模式生成技能模板"""
        skill_name = f"{pattern['task_type']}_{datetime.datetime.now().strftime('%Y%m%d')}"
        
        # 基础技能模板
        template = {
            "name": skill_name,
            "description": f"处理{pattern['task_type']}类型任务的技能",
            "trigger_phrases": self.generate_trigger_phrases(pattern),
            "implementation": self.generate_implementation(pattern),
            "examples": self.generate_examples(pattern),
            "notes": f"此技能基于{pattern['frequency']}个相似任务创建，首次创建于{pattern['first_date']}"
        }
        
        return template
        
    def generate_trigger_phrases(self, pattern):
        """生成触发短语"""
        triggers = []
        
        # 基于关键词生成触发短语
        keywords = pattern['description_pattern']
        
        for keyword in keywords[:5]:  # 取前5个关键词
            triggers.append(f"使用{keyword}")
            triggers.append(f"处理{keyword}")
            triggers.append(f"完成{keyword}任务")
            
        return triggers
        
    def generate_implementation(self, pattern):
        """生成实现代码"""
        tools = pattern['common_tools']
        
        implementation = {
            "tools": tools,
            "steps": self.generate_steps(pattern),
            "code": self.generate_code_snippet(pattern)
        }
        
        return implementation
        
    def generate_steps(self, pattern):
        """生成步骤"""
        steps = []
        
        # 基础步骤
        steps.append("1. 分析任务类型")
        steps.append(f"2. 使用相关工具：{', '.join(pattern['common_tools'])}")
        steps.append("3. 执行具体操作")
        steps.append("4. 返回结果")
        
        return steps
        
    def generate_code_snippet(self, pattern):
        """生成代码片段"""
        tools = pattern['common_tools']
        
        code = f"""
        # 技能实现示例
        tools = {tools}
        
        def execute_task(task_description):
            # 分析任务描述
            task_type = "{pattern['task_type']}"
            
            # 根据任务类型选择工具
            if task_type == "github":
                # GitHub相关操作
                pass
            elif task_type == "file_operation":
                # 文件操作
                pass
                
            # 执行具体操作
            # ... 
            
            return "任务完成"
        """
        
        return code
        
    def generate_examples(self, pattern):
        """生成使用示例"""
        examples = []
        
        examples.append(f"示例1: {pattern['task_type']}任务处理")
        examples.append(f"示例2: 使用{pattern['common_tools'][0]}执行操作")
        examples.append(f"示例3: 自动化{pattern['task_type']}流程")
        
        return examples
        
    def create_skill_file(self, template):
        """创建技能文件"""
        skill_file_path = f"/root/.openclaw/workspace/skills/{template['name']}/SKILL.md"
        
        skill_content = f"""---
name: {template['name']}
description: {template['description']}
---

# {template['name']}

{template['description']}

## 触发短语

{template['trigger_phrases']}

## 实现步骤

{template['implementation']['steps']}

## 代码示例

```python
{template['implementation']['code']}
```

## 使用示例

{template['examples']}

## 注意事项

{template['notes']}

## 工具列表

{template['implementation']['tools']}
"""
        
        # 确保目录存在
        os.makedirs(f"/root/.openclaw/workspace/skills/{template['name']}", exist_ok=True)
        
        # 写入技能文件
        with open(skill_file_path, 'w', encoding='utf-8') as f:
            f.write(skill_content)
            
        return skill_file_path
        
    def run(self):
        """执行技能创建"""
        print("正在分析任务历史...")
        
        patterns = self.analyze_task_patterns()
        
        if not patterns:
            print("未发现重复任务模式")
            return
            
        print(f"发现{len(patterns)}个重复任务模式")
        
        created_skills = []
        
        for pattern in patterns:
            # 生成技能模板
            template = self.generate_skill_template(pattern)
            
            # 创建技能文件
            skill_path = self.create_skill_file(template)
            
            created_skills.append({
                "skill_name": template['name'],
                "skill_path": skill_path,
                "pattern": pattern
            })
            
        # 保存创建结果
        result_file = "/root/.openclaw/workspace/skills/skill_creation_results.json"
        with open(result_file, 'w', encoding='utf-8') as f:
            json.dump({
                "timestamp": datetime.datetime.now().isoformat(),
                "created_skills": created_skills,
                "patterns_analyzed": len(patterns)
            }, f, indent=2)
            
        print(f"创建了{len(created_skills)}个新技能")
        
        return created_skills

if __name__ == "__main__":
    creator = SkillCreator()
    creator.run()