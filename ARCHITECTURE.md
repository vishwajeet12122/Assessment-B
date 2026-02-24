# 🔥 Self-Correcting Market Agent Architecture

## Overview
This system implements a **self-improving** market analysis agent using:
- Critic evaluation layer
- Feedback memory system
- Adaptive prompt injection
- Automatic retry on failure

**No fine-tuning required.** The system learns from mistakes through structured feedback.

---

## Architecture Layers

### Layer 1: Execution Layer
```
Query → RAG → Researcher → Analyst → Trader → Decision
```

### Layer 2: Evaluation Layer (Critic)
```
Decision → Critic Agent → Score (1-10) + Feedback
```

The critic evaluates for:
- Logical contradictions
- Missing risk factors
- Overconfidence
- Hallucinations
- Valuation awareness
- Time horizon clarity

### Layer 3: Feedback Memory
```
If score < 7 → Store in error_log.json
```

Stores:
- Query
- Decision
- Critic feedback
- Weaknesses
- Timestamp

### Layer 4: Adaptive Prompting
```
Load past mistakes → Inject into system prompts → Avoid repeating errors
```

Before each run, the system:
1. Loads recent failures
2. Extracts common weaknesses
3. Injects warnings into agent prompts

---

## Usage

### Standard Mode
```bash
python main.py
```
Runs with critic evaluation and auto-retry on low scores.

### Evaluation Mode
```bash
python main.py --evaluate
```
Tests against 4 high-quality evaluation questions designed to expose weaknesses.

### Direct Evaluation
```bash
python evaluate.py
```

---

## Test Questions

The system includes 4 evaluation-grade questions:

1. **Multi-Factor Macro Stress**
   - Tests: Conflicting signals, risk framing, multi-variable reasoning

2. **Contradictory Market Signals**
   - Tests: Valuation awareness, behavioral analysis, non-binary thinking

3. **Shock Scenario**
   - Tests: Sector rotation, risk management, time horizon clarity

4. **Long-Term Structural**
   - Tests: Causal reasoning, economic modeling, multi-variable logic

---

## How It Improves

### Iteration 1: Baseline
- Agent makes decision
- Critic scores it: 4/10
- Weaknesses: "Overlooked valuation risk, ignored macro conditions"
- Logged to memory

### Iteration 2: With Feedback
- System loads past mistakes
- Injects into prompts: "Previously overlooked valuation risk and macro conditions"
- Agent makes improved decision
- Critic scores it: 7/10

### Iteration N: Continuous Improvement
- Common weaknesses identified
- Prompts continuously refined
- Performance improves over time

---

## File Structure

```
agents/
  ├── critic.py          # Evaluation agent
  ├── researcher.py      # Enhanced with adaptive prompts
  ├── analyst.py         # Enhanced with adaptive prompts
  └── trader.py          # Enhanced with adaptive prompts

memory/
  ├── feedback_manager.py  # Manages error logs
  └── error_log.json       # Stores failures

workflow/
  └── graph.py           # Enhanced with critic + retry logic

test_questions.json      # Evaluation-grade test cases
evaluate.py             # Evaluation runner
main.py                 # Entry point with critic mode
```

---

## Why This Beats Fine-Tuning

| Approach | Cost | Speed | Adaptability | Reasoning Quality |
|----------|------|-------|--------------|-------------------|
| Fine-tuning | High | Slow | Static | Moderate |
| This System | Low | Fast | Dynamic | High |

**Key advantages:**
- Iterative improvement
- Self-correcting
- No dataset required
- Evolves with use
- Better for reasoning tasks

---

## Critic Scoring Guide

- **9-10**: Excellent - Comprehensive, risk-aware, well-reasoned
- **7-8**: Good - Solid analysis with minor gaps
- **5-6**: Mediocre - Missing key factors or overconfident
- **3-4**: Poor - Logical flaws or major omissions
- **1-2**: Critical - Dangerous recommendations

Threshold: **7** (below this triggers logging and retry)

---

## Next Steps

1. Run evaluation: `python main.py --evaluate`
2. Review `error_log.json` for patterns
3. Check `evaluation_results.json` for scores
4. System automatically improves on next runs

---

## Monitoring

Check feedback memory:
```python
from memory.feedback_manager import FeedbackManager

fm = FeedbackManager()
print(fm.get_common_weaknesses())
print(fm.get_recent_mistakes(5))
```

Clear logs (use with caution):
```python
fm.clear_logs()
```

---

**Built for production. Designed to improve. No fine-tuning required.**
