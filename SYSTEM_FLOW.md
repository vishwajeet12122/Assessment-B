# 🔥 System Flow Diagram

## Complete Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER QUERY                               │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FEEDBACK MANAGER                              │
│  • Load past mistakes from error_log.json                        │
│  • Extract common weaknesses                                     │
│  • Generate adaptive prompt                                      │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      RAG RETRIEVAL                               │
│  • Vector store similarity search                                │
│  • Retrieve relevant market history                              │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    RESEARCHER AGENT                              │
│  • Receives: Query + Context + Adaptive Prompt                   │
│  • Outputs: Market research summary                              │
│  • Focus: Macro factors, sector dynamics, risks                  │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                     ANALYST AGENT                                │
│  • Receives: Research + Adaptive Prompt                          │
│  • Outputs: Risk analysis & outlook                              │
│  • Focus: Valuation, time horizon, conflicting signals           │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      TRADER AGENT                                │
│  • Receives: Analysis + Adaptive Prompt                          │
│  • Outputs: BUY/SELL/HOLD decision                               │
│  • Focus: Position sizing, exit conditions, uncertainties        │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      CRITIC AGENT                                │
│  • Evaluates decision for:                                       │
│    - Logical contradictions                                      │
│    - Missing risk factors                                        │
│    - Overconfidence                                              │
│    - Hallucinations                                              │
│  • Outputs: Score (1-10) + Detailed feedback                     │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
                    ┌────────┴────────┐
                    │  Score >= 7?    │
                    └────────┬────────┘
                             │
                ┌────────────┴────────────┐
                │                         │
               YES                       NO
                │                         │
                ▼                         ▼
    ┌───────────────────┐    ┌──────────────────────┐
    │  RETURN RESULT    │    │  LOG TO MEMORY       │
    │  • Research       │    │  • Store failure     │
    │  • Analysis       │    │  • Record weaknesses │
    │  • Decision       │    └──────────┬───────────┘
    │  • Evaluation     │               │
    └───────────────────┘               ▼
                              ┌──────────────────────┐
                              │  RETRY WITH CONTEXT  │
                              │  • Enhanced prompt   │
                              │  • Previous feedback │
                              └──────────┬───────────┘
                                         │
                                         ▼
                              ┌──────────────────────┐
                              │  RE-RUN WORKFLOW     │
                              │  Researcher →        │
                              │  Analyst →           │
                              │  Trader →            │
                              │  Critic              │
                              └──────────────────────┘
```

## Data Flow

```
INPUT:
  Query: "Fed cuts rates while inflation high..."

ADAPTIVE PROMPT INJECTION:
  "Previously overlooked:
   1. Valuation risk
   2. Macro conditions
   3. Overconfident conclusions"

EXECUTION:
  Researcher → "Conflicting signals: rate cuts vs inflation..."
  Analyst   → "Risk-adjusted view: stagflation concerns..."
  Trader    → "HOLD with 30% cash, wait for clarity..."

EVALUATION:
  Critic    → Score: 8/10
              "Good risk awareness, minor: no sector rotation plan"

OUTPUT:
  ✅ Decision accepted
  📊 Feedback stored for future improvement
```

## Feedback Loop

```
Run 1: Score 4/10 → Log: "Missed valuation risk"
Run 2: Score 6/10 → Log: "Ignored macro conditions"
Run 3: Score 8/10 → Adaptive prompt working ✅
Run 4: Score 9/10 → System improving 🔥
```

## Key Components

### Memory System
```
memory/
  ├── feedback_manager.py    # Manages error logs
  └── error_log.json         # Structured failure data
      [
        {
          "timestamp": "2024-01-15T10:30:00",
          "query": "...",
          "score": 4,
          "weaknesses": ["Overlooked valuation", "Overconfident"],
          "summary": "Missing risk factors"
        }
      ]
```

### Evaluation Questions
```
test_questions.json
  ├── Multi-factor macro stress
  ├── Contradictory signals
  ├── Shock scenario
  └── Long-term structural
```

### Agents
```
agents/
  ├── researcher.py    # Market research
  ├── analyst.py       # Risk analysis
  ├── trader.py        # Decision making
  └── critic.py        # Evaluation
```

## Improvement Mechanism

```
Traditional Fine-Tuning:
  Collect data → Train model → Deploy → Static

This System:
  Run → Evaluate → Log failures → Inject feedback → Improve
  ↑                                                      │
  └──────────────────────────────────────────────────────┘
                    CONTINUOUS LOOP
```

## Performance Metrics

```
Evaluation Mode Output:
  ┌─────────────────────────────────────┐
  │ Question 1: Macro Stress            │
  │ Score: 7/10                         │
  │ Weaknesses: Missing sector rotation │
  ├─────────────────────────────────────┤
  │ Question 2: Contradictory Signals   │
  │ Score: 8/10                         │
  │ Weaknesses: None major              │
  ├─────────────────────────────────────┤
  │ Question 3: Shock Scenario          │
  │ Score: 6/10 → RETRY → 8/10          │
  │ Improvement: Added risk hedging     │
  ├─────────────────────────────────────┤
  │ Question 4: Long-term Structural    │
  │ Score: 9/10                         │
  │ Weaknesses: None                    │
  └─────────────────────────────────────┘
  
  Average: 8.0/10
  Pass Rate: 100% (all ≥7)
```

---

**This is production-grade self-correction without fine-tuning.**
