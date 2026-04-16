#!/usr/bin/env python3
"""
测试Enhanced Learning功能
"""

import subprocess
import os

def test_summarize_session():
    """测试会话摘要功能"""
    print("=== 测试会话摘要功能 ===")
    
    result = subprocess.run(
        ["python3", "/root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py", "summarize-session"],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        print("会话摘要功能测试成功")
        print(result.stdout)
        return True
    else:
        print("会话摘要功能测试失败")
        print(result.stderr)
        return False
        
def test_analyze_skills():
    """测试技能分析功能"""
    print("=== 测试技能分析功能 ===")
    
    result = subprocess.run(
        ["python3", "/root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py", "analyze-skills"],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        print("技能分析功能测试成功")
        print(result.stdout)
        return True
    else:
        print("技能分析功能测试失败")
        print(result.stderr)
        return False
        
def test_create_skill():
    """测试技能创建功能"""
    print("=== 测试技能创建功能 ===")
    
    result = subprocess.run(
        ["python3", "/root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py", "create-skill", "测试技能"],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        print("技能创建功能测试成功")
        print(result.stdout)
        return True
    else:
        print("技能创建功能测试失败")
        print(result.stderr)
        return False
        
def test_generate_report():
    """测试报告生成功能"""
    print("=== 测试报告生成功能 ===")
    
    result = subprocess.run(
        ["python3", "/root/.openclaw/workspace/skills/enhanced-learning/enhanced_learning.py", "generate-report"],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        print("报告生成功能测试成功")
        print(result.stdout)
        return True
    else:
        print("报告生成功能测试失败")
        print(result.stderr)
        return False
        
def test_directory_structure():
    """测试目录结构"""
    print("=== 测试目录结构 ===")
    
    required_dirs = [
        "/root/.openclaw/workspace/memory/long-term",
        "/root/.openclaw/workspace/memory/daily",
        "/root/.openclaw/workspace/memory/temporary",
        "/root/.openclaw/workspace/skills/stats",
        "/root/.openclaw/workspace/logs/learning"
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"{dir_path} 存在 ✓")
        else:
            print(f"{dir_path} 不存在 ✗")
            all_exist = False
            
    return all_exist
        
if __name__ == "__main__":
    print("开始测试Enhanced Learning功能")
    
    # 测试目录结构
    if not test_directory_structure():
        print("目录结构测试失败，需要创建目录")
        subprocess.run(["python3", "enhanced_learning.py"])
        
    # 测试各个功能
    tests = [
        ("会话摘要", test_summarize_session),
        ("技能分析", test_analyze_skills),
        ("技能创建", test_create_skill),
        ("报告生成", test_generate_report)
    ]
    
    all_pass = True
    for test_name, test_func in tests:
        print(f"\n--- 测试{test_name} ---")
        if not test_func():
            all_pass = False
            
    if all_pass:
        print("\n所有测试都通过 ✓")
    else:
        print("\n部分测试失败 ✗")