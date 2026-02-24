# 🚀 Command Reference

Quick reference for all available commands and usage patterns.

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Verify installation
python -c "import langchain; import google.generativeai; print('✅ All dependencies installed')"
```

## Configuration

```bash
# Create .env file
echo "GOOGLE_API_KEY=your_api_key_here" > .env

# Verify configuration
python config.py
```

## Running the System

### Interactive Mode
```bash
# Standard run with critic evaluation
python main.py

# Example queries:
# - "Should I buy NVDA given current valuation?"
# - "How will Fed rate cuts affect tech stocks?"
# - "Analyze risk in current market conditions"
```

### Evaluation Mode
```bash
# Run full test suite
python main.py --evaluate

# Output:
# - Runs 4 evaluation questions
# - Shows scores and feedback
# - Generates evaluation_results.json
# - Displays common weaknesses
```

### Demo Mode
```bash
# See self-correction in action
python demo_improvement.py

# Shows:
# - Run 1: Without feedback (baseline)
# - Run 2: With feedback (improved)
# - Improvement analysis
```

### Direct Evaluation
```bash
# Alternative evaluation runner
python evaluate.py

# Same as: python main.py --evaluate
```

## Programmatic Usage

### Basic Usage
```python
from workflow.graph import run_workflow

# Run with critic
result = run_workflow(
    "Should I buy NVDA?",
    enable_critic=True,
    retry_on_failure=True
)

print(result['decision'])
print(f"Score: {result['critic_score']}/10")
```

### Without Critic
```python
# Faster, no evaluation
result = run_workflow(
    "Market analysis query",
    enable_critic=False
)
```

### Custom Retry Threshold
```python
# Edit workflow/graph.py
CRITIC_THRESHOLD = 8  # Default is 7
```

## Monitoring & Analysis

### View Feedback Logs
```python
from memory.feedback_manager import FeedbackManager

fm = FeedbackManager()

# Get common weaknesses
weaknesses = fm.get_common_weaknesses()
print(weaknesses)
# Output: ['Overlooked valuation risk', 'Ignored macro conditions']

# Get recent mistakes
mistakes = fm.get_recent_mistakes(5)
for m in mistakes:
    print(f"Score: {m['score']}, Issue: {m['summary']}")
```

### Generate Adaptive Prompt
```python
from memory.feedback_manager import FeedbackManager

fm = FeedbackManager()
prompt = fm.generate_adaptive_prompt()
print(prompt)
# Shows what the system learned
```

### Clear Logs
```python
from memory.feedback_manager import FeedbackManager

fm = FeedbackManager()
fm.clear_logs()  # Use with caution
```

## Testing

### Run Single Test Question
```python
from workflow.graph import run_workflow
import json

# Load test questions
with open('test_questions.json', 'r') as f:
    data = json.load(f)

# Run first question
q = data['evaluation_questions'][0]
result = run_workflow(q['question'], enable_critic=True)

print(f"Score: {result['critic_score']}/10")
```

### Custom Test Question
```python
from workflow.graph import run_workflow

query = """
Your custom test question here.
Can include multiple factors, contradictions, etc.
"""

result = run_workflow(query, enable_critic=True, retry_on_failure=True)

evaluation = result['evaluation']
print(f"Score: {evaluation['score']}/10")
print(f"Weaknesses: {evaluation['weaknesses']}")
print(f"Recommendations: {evaluation['recommendations']}")
```

## Debugging

### Enable Verbose Output
```python
# In workflow/graph.py, add print statements
def run_workflow(query, enable_critic=True, retry_on_failure=True):
    print(f"Query: {query}")
    print(f"Adaptive prompt: {adaptive_prompt}")
    # ... rest of code
```

### Check Individual Agents
```python
from agents.researcher import researcher_node
from agents.analyst import analyst_node
from agents.trader import trader_node

state = {
    "query": "Test query",
    "context": "Test context",
    "adaptive_prompt": ""
}

# Test researcher
state = researcher_node(state)
print(state['research'])

# Test analyst
state = analyst_node(state)
print(state['analysis'])

# Test trader
state = trader_node(state)
print(state['decision'])
```

### Test Critic Directly
```python
from agents.critic import CriticAgent

critic = CriticAgent()
evaluation = critic.evaluate(
    query="Should I buy NVDA?",
    decision="Buy NVDA - strong growth expected"
)

print(f"Score: {evaluation['score']}/10")
print(f"Weaknesses: {evaluation['weaknesses']}")
```

## File Operations

### View Error Log
```bash
# Windows
type memory\error_log.json

# Unix/Mac
cat memory/error_log.json
```

### View Evaluation Results
```bash
# After running evaluation
type evaluation_results.json  # Windows
cat evaluation_results.json   # Unix/Mac
```

### Backup Logs
```bash
# Windows
copy memory\error_log.json memory\error_log_backup.json

# Unix/Mac
cp memory/error_log.json memory/error_log_backup.json
```

## Performance Monitoring

### Track Improvement Over Time
```python
import json
from datetime import datetime

# After each run, log performance
with open('performance_log.json', 'a') as f:
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'score': result['critic_score'],
        'query': query[:100]
    }
    f.write(json.dumps(log_entry) + '\n')
```

### Calculate Average Score
```python
import json

with open('memory/error_log.json', 'r') as f:
    logs = json.load(f)

if logs:
    avg_score = sum(log['score'] for log in logs) / len(logs)
    print(f"Average score: {avg_score:.1f}/10")
    print(f"Total runs: {len(logs)}")
```

## Common Workflows

### Daily Testing
```bash
# Morning: Run evaluation
python main.py --evaluate

# Review results
type evaluation_results.json

# Check for patterns
python -c "from memory.feedback_manager import FeedbackManager; fm = FeedbackManager(); print(fm.get_common_weaknesses())"
```

### Production Deployment
```python
# production.py
from workflow.graph import run_workflow
import logging

logging.basicConfig(level=logging.INFO)

def analyze_market(query):
    try:
        result = run_workflow(
            query,
            enable_critic=True,
            retry_on_failure=True
        )
        
        if result['critic_score'] >= 7:
            return {
                'status': 'success',
                'decision': result['decision'],
                'score': result['critic_score']
            }
        else:
            return {
                'status': 'low_confidence',
                'decision': result['decision'],
                'score': result['critic_score'],
                'warnings': result['evaluation']['weaknesses']
            }
    except Exception as e:
        logging.error(f"Error: {e}")
        return {'status': 'error', 'message': str(e)}
```

### Batch Processing
```python
# batch_analyze.py
from workflow.graph import run_workflow
import json

queries = [
    "Should I buy NVDA?",
    "How will Fed rate cuts affect markets?",
    "Analyze current tech sector risk"
]

results = []
for query in queries:
    result = run_workflow(query, enable_critic=True)
    results.append({
        'query': query,
        'score': result['critic_score'],
        'decision': result['decision']
    })

with open('batch_results.json', 'w') as f:
    json.dump(results, f, indent=2)
```

## Environment Variables

```bash
# Required
GOOGLE_API_KEY=your_key_here

# Optional (for future extensions)
MODEL_NAME=gemini-2.5-flash
CRITIC_THRESHOLD=7
RETRY_ENABLED=true
```

## Troubleshooting Commands

### Check API Connection
```python
import google.generativeai as genai
from config import GOOGLE_API_KEY

genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')
response = model.generate_content("Test")
print("✅ API connection working")
```

### Verify RAG System
```python
from rag.vector_store import build_vector_store

vectorstore = build_vector_store()
docs = vectorstore.similarity_search("test query", k=2)
print(f"✅ Retrieved {len(docs)} documents")
```

### Reset System
```bash
# Clear logs
python -c "from memory.feedback_manager import FeedbackManager; FeedbackManager().clear_logs()"

# Remove evaluation results
rm evaluation_results.json  # Unix/Mac
del evaluation_results.json  # Windows
```

## Quick Reference

| Command | Purpose |
|---------|---------|
| `python main.py` | Interactive mode |
| `python main.py --evaluate` | Run test suite |
| `python demo_improvement.py` | See self-correction |
| `python evaluate.py` | Alternative evaluation |
| `python config.py` | Verify configuration |

## Next Steps

1. **First run**: `python demo_improvement.py`
2. **Full test**: `python main.py --evaluate`
3. **Production**: Import and use `run_workflow()`
4. **Monitor**: Check `error_log.json` regularly

---

**For detailed documentation, see README.md and ARCHITECTURE.md** 🔥
