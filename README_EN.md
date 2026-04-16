# Enhanced Learning Skill for OpenClaw

## What is Enhanced Learning?

Enhanced Learning is an OpenClaw skill that mimics Hermes Agent's powerful self-learning capabilities. It enables OpenClaw agents to:

- Learn from conversation history
- Extract important insights into long-term memory
- Analyze skill usage patterns and optimize skills
- Create new skills from recurring task patterns
- Run daily learning cycles automatically
- Build personalized user models
- Connect memories across sessions
- Evolve skills based on usage feedback

## Why This Skill?

### Hermes Agent Limitations
Hermes Agent is a powerful self-learning AI agent framework with 84.9k stars on GitHub. However:
- **SSL Connection Issues**: Many users encounter SSL connection problems when installing Hermes
- **Migration Complexity**: Migrating from OpenClaw to Hermes requires significant changes
- **English Only**: Hermes lacks Chinese documentation and local support
- **LLM Dependency**: Hermes requires LLM access for full functionality

### Enhanced Learning Solution
Enhanced Learning solves these problems:
- ✅ **No SSL Issues**: Works entirely within OpenClaw ecosystem
- ✅ **No Migration**: Keeps your existing OpenClaw configuration intact  
- ✅ **Chinese Support**: Full Chinese documentation and local support
- ✅ **Hermes Features**: Mimics Hermes' core self-learning capabilities
- ✅ **LLM Simulation**: Simulates LLM-powered analysis without LLM dependency
- ✅ **User Modeling**: Builds personalized profiles
- ✅ **Cross-session Memory**: Intelligent memory connection across sessions

## Core Features

### 1. Three-layer Memory System
- **Long-term Memory**: MEMORY.md (curated, important information)
- **Daily Memory**: HEARTBEAT.md (daily tasks and status)
- **Temporary Memory**: Session context (current conversation details)

### 2. Memory Summarization
- Regularly summarizes conversation history
- Extracts key decisions, preferences, skills, and experiences
- Removes irrelevant information to keep memory concise
- **LLM-powered Analysis**: Intelligent analysis of conversation content

### 3. Skill Analytics
- Records skill usage frequency and success rates
- Analyzes skill execution time
- Identifies redundant steps in skills
- Optimizes SKILL.md file content

### 4. Skill Creation
- Identifies recurring task patterns
- Analyzes task steps and required tools
- Generates SKILL.md templates
- Fills skill descriptions and usage methods
- **Intelligent Pattern Recognition**: Deep learning of task patterns

### 5. User Modeling
- Records user preferences and habits
- Creates personalized skill profiles
- Predicts user needs and provides recommendations
- **Honcho-style Modeling**: Hermes-inspired user modeling system

### 6. Cross-session Memory
- Connects memories across different sessions
- Memory association and referencing
- Memory importance scoring
- **FTS5 Implementation**: Hermes-style cross-session memory

### 7. Skill Evolution Loop
- Collects skill usage feedback
- Automatically adjusts skill parameters
- Skill evolution mechanism based on feedback
- **Self-improvement**: Hermes-style skill evolution

## Installation

```bash
# Clone the repository
git clone https://github.com/shenhu919/openclaw-enhanced-learning.git
cd openclaw-enhanced-learning

# Copy to your OpenClaw workspace
cp -r enhanced-learning /your-openclaw-workspace/skills/
```

## Usage Examples

### Memory Summarization
```bash
# Summarize current session, extract important information
python3 enhanced_learning.py summarize-session

# Regularly clean and optimize memory files
python3 enhanced_learning.py optimize-memory
```

### Skill Optimization
```bash
# Analyze skill usage patterns
python3 enhanced_learning.py analyze-skills

# Optimize a specific skill file
python3 enhanced_learning.py optimize-skill [skill-name]

# Create new skill template
python3 enhanced_learning.py create-skill [task-description]

# Optimize most frequently used skills
python3 optimized.py
```

### Advanced Features
```bash
# Intelligent skill creation (from task patterns)
python3 skill_creation.py

# User modeling analysis
python3 user_modeling.py

# Cross-session memory management
python3 cross_session_memory.py

# Generate learning report
python3 enhanced_learning.py generate-report
```

## Cron Integration

Add to your OpenClaw HEARTBEAT.md:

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

## Configuration

```json
{
  "memory_summary_frequency": "weekly",
  "skill_analysis_frequency": "daily", 
  "learning_loop_enabled": true,
  "max_memory_entries": 100,
  "min_success_rate": 0.7,
  "auto_skill_creation": true,
  "llm_enabled": false,
  "user_modeling_enabled": true,
  "cross_session_enabled": true
}
```

## Testing

```bash
python3 test.py
```

## Architecture

Enhanced Learning uses a multi-phase approach:

### Phase 1: Memory System Enhancement
- Create layered memory architecture
- Implement memory summarization
- Test memory optimization effectiveness

### Phase 2: Skill Learning Loop
- Record skill usage patterns
- Analyze skill efficiency  
- Optimize skill files

### Phase 3: Advanced Features
- Intelligent skill creation from patterns
- Personalized user modeling
- Cross-session memory management
- Skill evolution based on feedback

## Project Benefits

### For OpenClaw Users
- Self-learning capabilities without installing Hermes
- Progressive upgrades without migration risks
- Enhanced memory management
- Automated skill optimization
- Personalized user experience
- Intelligent skill creation

### For Developers
- Open-source implementation
- Easy to understand and modify
- Well-documented Chinese resources
- MIT License for reuse and modification
- Hermes-inspired functionality
- No external API dependencies

## Technical Implementation

This skill implements Hermes Agent's core concepts in OpenClaw:

1. **Memory Layers**: MEMORY.md + HEARTBEAT.md + session logs
2. **Skill Learning**: Recording and analyzing skill usage
3. **Skill Creation**: Creating new skills from patterns
4. **User Modeling**: Building personalized profiles
5. **Cross-session Memory**: Connecting memories across sessions
6. **Skill Evolution**: Self-improvement based on feedback

All features are tested and ready to use immediately.

## License

MIT License - see [LICENSE.md](LICENSE.md)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## Acknowledgments

- **Hermes Agent**: Inspiration from Nous Research's Hermes Agent
- **OpenClaw**: Integration with OpenClaw ecosystem
- **Original Developers**: Created by lingzi-digital-soul