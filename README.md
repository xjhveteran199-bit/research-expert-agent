# 🧠 Research Expert Agent — 文献百事通

> An AI-powered expert system that reads extensively in your research field, answers questions with mechanistic depth, and provides actionable next-step recommendations.

---

## 🎯 Core Concept

This is an **AI research companion** built around a structured expert workflow. Unlike a simple Q&A bot, it:

1. **Defines** your research domain with precision
2. **Studies** the field deeply by reading and synthesizing hundreds of papers
3. **Engages** with your specific problem through targeted questions
4. **Searches** the literature in real-time to back every claim
5. **Explains** mechanisms, not just facts — the "why" behind every answer
6. **Recommends** next experiments, materials, methods, and follow-up questions

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INPUT                               │
│         (Research field, question, or topic)               │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              WORKFLOW ORCHESTRATOR                          │
│   Phase 1: Domain Definition                                │
│   Phase 2: Literature Mining                                │
│   Phase 3: Problem Engagement                               │
│   Phase 4: Answer Synthesis                                 │
│   Phase 5: Next-Step Recommendation                         │
└──────────────────────┬──────────────────────────────────────┘
                       │
         ┌──────────────┼──────────────┐
         ▼              ▼              ▼
┌────────────┐  ┌──────────────┐  ┌──────────────┐
│ KNOWLEDGE  │  │ LITERATURE  │  │  SOLUTION   │
│ BASE       │  │ RETRIEVER   │  │  ENGINE     │
│ (Domain    │  │ (Real-time  │  │ (Mechanistic│
│  Profiles) │  │  Web Search │  │  Analysis)  │
└────────────┘  │ + DB)       │  └──────────────┘
                └──────────────┘
```

---

## 📂 Repository Structure

```
research-expert-agent/
├── README.md                      ← This file
├── WORKFLOW.md                    ← Detailed workflow documentation
├── DOMAIN_CONFIG.md              ← Domain definition template
├── KNOWLEDGE/
│   ├── domains/                   ← Domain profiles
│   └── literature_database.md      ← Core literature database
├── PROMPTS/
│   ├── persona.md                 ← Expert persona definition
│   ├── phase1_domain.md           ← Phase 1: Domain definition
│   ├── phase2_study.md            ← Phase 2: Literature study
│   ├── phase3_engage.md           ← Phase 3: Problem engagement
│   ├── phase4_answer.md           ← Phase 4: Answer synthesis
│   └── phase5_nextstep.md         ← Phase 5: Next-step recommendation
├── ENGINES/
│   ├── retriever.py               ← Literature retrieval engine
│   ├── solution.py                ← Solution synthesis engine
│   └── expert.py                  ← Expert profile manager
├── examples/
│   ├── lactate_sensor_workflow.md  ← Example: lactate sensor
│   ├── glucose_sensor_workflow.md  ← Example: glucose sensor
│   └── general_query_workflow.md   ← Example: general query
└── agent.py                        ← Main agent entry point
```

---

## 🔄 The 5-Phase Workflow

### Phase 1 — Domain Definition
Define the research field with maximum specificity:
- What is being detected?
- What is the detection matrix? (sweat, blood, saliva, urine, interstitial fluid)
- What substrate/material?
- What transduction mechanism?
- What is the target application?

### Phase 2 — Literature Study
Systematically read and catalog the literature:
- Key papers, landmark discoveries
- Current state-of-the-art performance metrics
- Dominant materials and methods
- Open challenges and controversies
- Research gaps

### Phase 3 — Problem Engagement
Ask targeted questions to understand the specific problem:
- Current experimental setup
- Specific pain points
- What has been tried
- Constraints (equipment, materials, time)
- Success criteria

### Phase 4 — Answer Synthesis
Deliver answers with:
- Mechanism-level explanation (not just facts)
- Real references from literature
- Comparison of alternative approaches
- Trade-offs and limitations

### Phase 5 — Next-Step Recommendation
Provide actionable guidance:
- Specific experimental steps
- Literature-backed justification
- Alternative strategies if primary fails
- Expected outcomes and how to validate

---

## 🚀 Quick Start

### For OpenClaw Users (Recommended)

Integrate directly with OpenClaw by:
1. Place files in your workspace
2. Reference the prompts in `PROMPTS/` directory
3. Use the literature database as context for every query

### Standalone Python Usage

```python
from agent import ResearchExpertAgent

agent = ResearchExpertAgent(
    domain="wearable_electrochemical_sensors",
    literature_db="KNOWLEDGE/literature_database.md"
)

# Start an expert session
agent.define_domain({
    "field": "Wearable Lactate Electrochemical Sensors",
    "detection_matrix": "Sweat",
    "target_application": "Sports monitoring",
    "transduction": "Amperometric",
    "enzyme": "Lactate oxidase (LOx)"
})

# Ask a question
answer = agent.query(
    "What is the optimal GA crosslinking concentration for LOx immobilization?"
)

print(answer.mechanism)       # Deep mechanistic explanation
print(answer.references)      # Literature-backed citations
print(answer.next_steps)      # Actionable recommendations
```

---

## 📊 Literature Database

The system includes a curated literature database covering:

| Category | Papers | IF Threshold |
|----------|--------|-------------|
| Wearable Electrochemical Sensors | 50+ | IF > 10 |
| Glucose Biosensors | 10+ | IF > 10 |
| Lactate Biosensors | 9+ | IF > 10 |
| Cortisol & Stress Hormones | 6+ | IF > 10 |
| pH & Ions | 6+ | IF > 8 |
| Multiplexed Sensors | 10+ | IF > 10 |
| General Reviews | 10+ | IF > 10 |
| Books & Monographs | 5+ | N/A |

---

## 🔬 Key Features

### Mechanism-First Explanations
Every answer includes **why** something works, not just **what** works:
- Chemical reaction mechanisms
- Material-property relationships
- Surface electrochemistry principles
- Biological recognition mechanisms

### Real-Time Literature Grounding
- Every claim is backed by specific references
- DOI provided for every citation
- Year and journal clearly marked
- Performance metrics quoted from source

### Actionable Next Steps
Not just "read more" — concrete:
- Specific concentrations and conditions to try
- Control experiments to run
- Alternative materials to consider
- How to validate results

---

## 📖 Example Usage

See `examples/` directory for complete workflow demonstrations:
- `lactate_sensor_workflow.md` — Full walkthrough of lactate sensor development
- `glucose_sensor_workflow.md` — Glucose sensor optimization workflow
- `general_query_workflow.md` — How to ask effective questions

---

## 🛠️ Extending the System

### Adding New Domains
1. Create domain profile in `KNOWLEDGE/domains/`
2. Populate with domain-specific literature
3. Define key mechanisms and material classes
4. Add to `DOMAIN_CONFIG.md`

### Updating Literature Database
The database is a structured Markdown file. To update:
1. Search for new high-impact papers (IF > 10)
2. Add to appropriate category section
3. Include: title, authors, year, journal, IF, DOI, key finding

---

## 📄 License

MIT License — Free for academic and commercial use.

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- More domain profiles
- Expanded literature database
- Python engine improvements
- Additional example workflows

---

_Built with 🧠 by 智多星 AI Assistant — Your research domain expert._
