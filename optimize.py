#!/usr/bin/env python3
"""
技能优化脚本
优化使用频率最高的技能
"""

import json
import os
from pathlib import Path

SKILL_DIR = "/root/.openclaw/workspace/skills"
STATS_FILE = SKILL_DIR + "/stats/skill-frequency.json"

def optimize_top_skills():
    """优化使用频率最高的技能"""
    print("正在优化使用频率最高的技能...")
    
    # 读取技能统计数据
    if not os.path.exists(STATS_FILE):
        print("技能统计数据文件不存在")
        return
        
    with open(STATS_FILE, 'r', encoding='utf-8') as f:
        skill_stats = json.load(f)
        
    # 找到使用频率最高的技能
    sorted_skills = sorted(
        skill_stats.items(),
        key=lambda x: x[1]["usage_count"],
        reverse=True
    )
    
    # 优化前5个技能
    top_skills = sorted_skills[:5]
    
    print("使用频率最高的5个技能:")
    for skill, stats in top_skills:
        print(f"  {skill}: {stats['usage_count']}次使用")
        
    # 优化每个技能
    for skill, stats in top_skills:
        optimize_skill(skill)
        
def optimize_skill(skill_name):
    """优化指定的技能"""
    print(f"优化技能: {skill_name}")
    
    skill_path = SKILL_DIR + "/" + skill_name + "/SKILL.md"
    if not os.path.exists(skill_path):
        print(f"技能 {skill_name} 不存在")
        return
        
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
        
    # 分析技能文件结构
    lines = skill_content.split('\n')
    
    # 检查是否有明确的实现步骤
    has_implementation = False
    for line in lines:
        if line.startswith("## 实现步骤") or line.startswith("## 使用方法"):
            has_implementation = True
            break
            
    # 如果没有明确的实现步骤，添加一个
    if not has_implementation:
        optimized_content = skill_content + "\n\n## 实现步骤\n\n该技能的实现步骤可以根据具体需求进行调整。\n\n## 注意事项\n\n1. 确保在执行前进行必要的准备工作\n2. 处理可能出现的异常情况\n3. 记录执行结果以供后续分析"
        
        with open(skill_path, 'w', encoding='utf-8') as f:
            f.write(optimized_content)
            
        print(f"技能 {skill_name} 已优化（添加实现步骤）")
    else:
        print(f"技能 {skill_name} 结构已完整，无需优化")

if __name__ == "__main__":
    optimize_top_skills()