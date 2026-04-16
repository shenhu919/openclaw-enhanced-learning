#!/usr/bin/env python3
"""
尝试通过GitHub API创建仓库
"""

import subprocess
import os

def try_gh_cli():
    """尝试使用GitHub CLI创建仓库"""
    print("尝试使用GitHub CLI创建仓库...")
    
    # 设置环境变量
    env = os.environ.copy()
    env['GH_TOKEN'] = ''
    
    try:
        # 创建仓库
        result = subprocess.run(
            ['gh', 'repo', 'create', 'openclaw-enhanced-learning', 
             '--description', 'Enhanced Learning Skill for OpenClaw - mimics Hermes Agent\'s learning loop',
             '--public'],
            capture_output=True,
            text=True,
            env=env
        )
        
        if result.returncode == 0:
            print(f"✅ 仓库创建成功")
            print(f"输出: {result.stdout}")
            return True
        else:
            print(f"❌ 创建失败: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ GitHub CLI调用失败: {e}")
        return False
        
def try_git_setup():
    """设置Git配置并准备上传"""
    print("设置Git配置...")
    
    # 配置Git全局设置
    subprocess.run(['git', 'config', '--global', 'user.email', '2634473879@qq.com'])
    subprocess.run(['git', 'config', '--global', 'user.name', 'lingzi-digital-soul'])
    
    print("✅ Git配置完成")
    
    # 显示当前仓库状态
    print("当前Git仓库状态:")
    subprocess.run(['git', 'status'])
    
    return True

def generate_upload_instructions():
    """生成上传指南"""
    print("=== GitHub仓库上传指南 ===\n")
    
    print("已完成的工作:")
    print("✅ 项目文件已打包到 /tmp/openclaw-enhanced-learning")
    print("✅ Git仓库已初始化")
    print("✅ 文件已提交")
    print("✅ Git配置已完成")
    
    print("\n需要完成的步骤:")
    print("1. 登录GitHub网站: https://github.com")
    print("2. 点击右上角的 '+' 按钮，选择 'New repository'")
    print("3. 设置仓库信息:")
    print("   - Repository name: openclaw-enhanced-learning")
    print("   - Description: Enhanced Learning Skill for OpenClaw - mimics Hermes Agent's learning loop")
    print("   - Visibility: Public")
    print("   - 不要添加README.md、.gitignore、许可证等文件")
    print("4. 点击 'Create repository'")
    print("5. 复制仓库URL（格式: https://github.com/2634473879/openclaw-enhanced-learning.git）")
    
    print("\n上传命令:")
    print("cd /tmp/openclaw-enhanced-learning")
    print("git remote add origin https://github.com/2634473879/openclaw-enhanced-learning.git")
    print("git branch -M main")
    print("git push -u origin main")
    
    print("\n注意事项:")
    print("1. 密码是你的GitHub密码")
    print("2. 用户名可能需要使用2634473879而不是lingzi-digital-soul")
    print("3. 如果用户名不同，修改命令中的用户名")
    print("4. GitHub可能会要求输入密码或使用token")
    
    print("\n备用方案:")
    print("如果没有GitHub账号密码，可以使用GitHub token:")
    print("1. 登录GitHub")
    print("2. 访问 https://github.com/settings/tokens")
    print("3. 点击 'Generate new token'")
    print("4. 设置权限：repo, read:org")
    print("5. 生成token")
    print("6. 使用token上传:")
    print("   git remote add origin https://github.com/2634473879/openclaw-enhanced-learning.git")
    print("   git push -u origin main")
    
    print("\n建议的仓库描述:")
    print("Enhanced Learning Skill for OpenClaw")
    print("This OpenClaw skill mimics Hermes Agent's learning loop and memory system,")
    print("enabling self-learning capabilities without installing Hermes.")
    
    return True

if __name__ == "__main__":
    print("=== GitHub仓库创建脚本 ===")
    
    # 尝试GitHub CLI
    # gh_cli_success = try_gh_cli()
    
    # 设置Git配置
    git_success = try_git_setup()
    
    # 生成上传指南
    generate_upload_instructions()
    
    if git_success:
        print("✅ Git配置完成")
        print("✅ 上传指南生成完成")
        print("\n请按指南步骤操作")
    else:
        print("❌ 设置失败")