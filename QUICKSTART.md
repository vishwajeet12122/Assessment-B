# 🚀 Quick Start Guide

## Installation

```bash
pip install -r requirements.txt
```

## Setup

1. Configure your API key in `.env`:
```
GOOGLE_API_KEY=your_key_here
```

2. Verify configuration:
```bash
python config.py
```

## Usage

### Interactive Mode
```bash
python main.py
```

Example query:
```
The Federal Reserve cuts interest rates unexpectedly while inflation 
remains above target. Tech earnings are mixed, and oil prices spike 
due to geopolitical tensions. How should a diversified investor 
rebalance their portfolio?
```

Output includes:
- Research summary
- Risk analysis
- Trading decision
- **Critic evaluation with score**

### Evaluation Mode
```bash
python main.py --evaluate
```

Runs 4 evaluation-grade test questions and generates:
- Individual scores
- Average performance
- Common weaknesses
- Detailed feedback

Results saved to `evaluation_results.json`

## Understanding Output

### Critic Score
- **9-10**: Excellent reasoning
- **7-8**: Good with minor gaps
- **5-6**: Mediocre, missing factors
- **3-4**: Poor, logical flaws
- **1-2**: Critical issues

### Auto-Retry
If score < 7, system automatically:
1. Logs failure to `memory/error_log.json`
2. Retries with enhanced context
3. Re-evaluates decision

### Adaptive Learning
On subsequent runs, system:
1. Loads past mistakes
2. Injects warnings into prompts
3. Avoids repeating errors

## Monitoring

View feedback logs:
```python
from memory.feedback_manager import FeedbackManager

fm = FeedbackManager()

# Common weaknesses
print(fm.get_common_weaknesses())

# Recent failures
print(fm.get_recent_mistakes(5))
```

## Test Questions

Located in `test_questions.json`:
1. Multi-factor macro stress
2. Contradictory market signals
3. Shock scenario
4. Long-term structural analysis

## Architecture

See `ARCHITECTURE.md` for detailed system design.

## Troubleshooting

**Low scores?**
- Check `error_log.json` for patterns
- Review critic feedback
- System will improve automatically

**API errors?**
- Verify `.env` configuration
- Check API key validity
- Ensure sufficient quota

**Import errors?**
- Run `pip install -r requirements.txt`
- Verify Python version (3.8+)

---

**Ready to test?** Run `python main.py --evaluate`
