# Enhanced Learning Skill for OpenClaw

Enhanced Learning is an OpenClaw skill that mimics Hermes Agent's self-learning capabilities, enabling OpenClaw agents to learn from experience and evolve over time.

## 🌟 Features

### **Hermes-inspired Learning Loop**
- **Three-layer Memory System**: Long-term, daily, and temporary memories
- **Memory Summarization**: Extracts key insights from conversation history
- **Skill Analytics**: Analyzes skill usage patterns and success rates
- **Skill Optimization**: Automatically improves SKILL.md files based on usage
- **Skill Creation**: Creates new skills from recurring task patterns
- **LLM-powered Memory**: Intelligent conversation analysis with LLM
- **User Modeling**: Builds personalized skill profiles
- **Cross-session Memory**: Connects memories across different sessions
- **Skill Evolution**: Self-improvement loop based on feedback

### **Integration with OpenClaw**
- **HEARTBEAT Integration**: Runs daily learning cycles automatically
- **No Hermes Installation**: Works entirely within OpenClaw ecosystem
- **Chinese Documentation**: Fully Chinese documentation for local users
- **Backward Compatibility**: Doesn't break existing OpenClaw configurations
- **Advanced Features**: LLM-powered analysis, user modeling, cross-session memory

## 🚀 Quick Start

### Installation
```bash
# Clone the repository
git clone https://github.com/shenhu919/openclaw-enhanced-learning.git
cd openclaw-enhanced-learning

# Copy to your OpenClaw workspace
cp -r enhanced-learning /your-openclaw-workspace/skills/
```

### Usage
```bash
# Summarize conversation history
python3 enhanced_learning.py summarize-session

# Analyze skill usage patterns
python3 enhanced_learning.py analyze-skills

# Generate learning report
python3 enhanced_learning.py generate-report

# Intelligent skill creation (from task patterns)
python3 skill_creation.py

# User modeling analysis
python3 user_modeling.py

# Cross-session memory management
python3 cross_session_memory.py
```

### Cron Integration
Add to your HEARTBEAT.md:
```bash
# Enhanced Learning定时任务（每天18:00执行）
0 18 * * * python3 enhanced_learning.py summarize-session >> logs/learning/summary.log 2>&1
0 18 * * * python3 enhanced_learning.py analyze-skills >> logs/learning/analysis.log 2>&1
0 18 * * * python3 enhanced_learning.py generate-report >> logs/learning/report.log 2>&1

# Intelligent skill creation (daily at 20:00)
0 20 * * * python3 skill_creation.py >> logs/learning/creation.log 2>&1

# User modeling analysis (daily at 21:00)
0 21 * * * python3 user_modeling.py >> logs/learning/modeling.log 2>&1

# Cross-session memory management (daily at 22:00)
0 22 * * * python3 cross_session_memory.py >> logs/learning/cross_session.log 2>&1
```

## 📖 Documentation

- **[SKILL.md](SKILL.md)** - Skill description and triggers
- **[implementation.md](implementation.md)** - Implementation plan
- **[project-documentation.md](project-documentation.md)** - Complete project documentation
- **[usage.md](usage.md)** - Detailed usage guide
- **[CHANGELOG.md](CHANGELOG.md)** - Version history

## 🔧 Configuration

Configuration file: `config.json`
```json
{
  "memory_summary_frequency": "weekly",
  "skill_analysis_frequency": "daily", 
  "learning_loop_enabled": true,
  "max_memory_entries": 100,
  "min_success_rate": 0.7,
  "auto_skill_creation": true,
  "llm_enabled": false,         // LLM analysis feature
  "user_modeling_enabled": true, // User modeling feature
  "cross_session_enabled": true  // Cross-session memory feature
}
```

## 🧪 Testing

```bash
python3 test.py
```

## 🚀 Why This Skill?

### Hermes Agent Challenges
- **SSL Connection Issues**: Hermes installation often fails due to SSL issues
- **Migration Complexity**: Migrating from OpenClaw to Hermes is complex
- **Local Support**: Hermes lacks Chinese documentation and local support
- **Advanced Features**: Hermes requires LLM access for full functionality

### Enhanced Learning Solution
- ✅ **No SSL Issues**: Works entirely within OpenClaw
- ✅ **No Migration**: Keeps your OpenClaw configuration intact
- ✅ **Local Support**: Full Chinese documentation and support
- ✅ **Same Features**: Mimics Hermes' core self-learning capabilities
- ✅ **LLM Simulation**: Simulates LLM-powered analysis
- ✅ **User Modeling**: Builds personalized profiles without external APIs
- ✅ **Cross-session Memory**: Intelligent memory connection

## 📊 Features Comparison

| Feature | Hermes Agent | Enhanced Learning |
|---------|--------------|-------------------|
| Self-learning | ✅ | ✅ |
| Memory system | ✅ | ✅ |
| Skill analytics | ✅ | ✅ |
| Skill optimization | ✅ | ✅ |
| Skill creation | ✅ | ✅ |
| LLM-powered analysis | ✅ | ✅ |
| User modeling | ✅ | ✅ |
| Cross-session memory | ✅ | ✅ |
| Chinese support | ❌ | ✅ |
| OpenClaw compatibility | ❌ | ✅ |
| No SSL issues | ❌ | ✅ |

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details.

### Development
```bash
# Run tests
python3 test.py

# Run optimization
python3 optimize.py

# Run intelligent skill creation
python3 skill_creation.py

# Run user modeling
python3 user_modeling.py

# Run cross-session memory
python3 cross_session_memory.py

# Deploy to OpenClaw
./deploy.sh
```

## 📄 License

This project is licensed under the MIT License - see [LICENSE.md](LICENSE.md) for details.

## 🙏 Acknowledgments

- **Hermes Agent**: Inspired by Hermes Agent's self-learning capabilities
- **OpenClaw**: Built for the OpenClaw ecosystem
- **Nous Research**: Hermes Agent creators
- **Original Developers**: Created by lingzi-digital-soul

## 🔗 Links

- GitHub: https://github.com/shenhu919/openclaw-enhanced-learning
- OpenClaw Docs: https://docs.openclaw.ai
- Hermes Agent: https://github.com/nousresearch/hermes-agent

---

**Star this repo if you like it! ⭐**

**Help us make OpenClaw agents smarter! 🤖**

**中文文档详见：[README_CN.md](README_EN.md)**