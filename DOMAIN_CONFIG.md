# Domain Configuration
# 领域配置文件

This file defines research domain templates for the Research Expert Agent.
使用此文件定义研究领域模板。

---

## How to Define a New Domain

Copy the template below and fill in your research context:

```yaml
domain_profile:
  id: "your_domain_id"           # Unique slug (e.g., "wearable_lactate_electrochemical")
  name: "Your Domain Name"        # Human-readable name
  classification:
    analyte: "What are you detecting?"
    matrix: "What is the detection medium?"
    substrate: "What is the electrode/material?"
    transduction: "What measurement principle?"
    recognition: "What provides selectivity?"
    application: "What is the goal?"
    fabrication: "How is it made?"
    collection: "How is sample obtained?"
  subproblems:
    - "Key challenge 1"
    - "Key challenge 2"
  gaps:
    - "Unresolved problem in the field"
  state_of_the_art:
    LOD: "detection limit range"
    linear_range: "linear range"
    stability: "stability duration"
    response_time: "response time"
```

---

## Pre-Defined Domains

### 1. Wearable Lactate Electrochemical Sensor
**ID:** `wearable_lactate_electrochemical`

```yaml
analyte: "Lactate"
matrix: "Sweat"
substrate: "Flexible polymer / Textile"
transduction: "Amperometric"
recognition: "Lactate Oxidase (LOx)"
application: "Sports Performance Monitoring"
fabrication: "Drop-casting, Screen printing, Embroidery"
collection: "Passive (natural secretion)"
```

**Key Sub-problems:**
- Enzyme immobilization stability (GA, EDC/NHS, physical)
- Anti-interference (ascorbic acid, uric acid)
- MXene-PB signal transduction
- Microfluidic sweat collection
- Long-term calibration and drift

### 2. Wearable Glucose Electrochemical Sensor
**ID:** `wearable_glucose_electrochemical`

```yaml
analyte: "Glucose"
matrix: "Sweat / Interstitial Fluid"
substrate: "Flexible polymer / Textile"
transduction: "Amperometric"
recognition: "Glucose Oxidase (GOx)"
application: "Diabetes Management"
fabrication: "Screen printing, Laser engraving"
collection: "Passive / Iontophoresis"
```

### 3. Wearable Cortisol Electrochemical Sensor
**ID:** `wearable_cortisol_electrochemical`

```yaml
analyte: "Cortisol"
matrix: "Sweat"
substrate: "Flexible polymer"
transduction: "Impedimetric / Amperometric"
recognition: "Antibody / Aptamer / MIP"
application: "Stress Monitoring"
fabrication: "Microfluidic integration, Iontophoresis"
collection: "Iontophoresis (electrically driven)"
```

---

## Creating a Custom Domain

### Step 1: Identify Your Research Field

Answer these questions:
1. **What** are you detecting? (analyte)
2. **Where** does it come from? (matrix)
3. **How** does the sensor work? (transduction)
4. **What** makes it selective? (recognition)
5. **What** is it for? (application)

### Step 2: Map to Standard Classification

| Category | Options |
|----------|---------|
| analyte_class | Glucose, Lactate, Cortisol, Uric Acid, pH, Na⁺, K⁺, ... |
| matrix_class | Sweat, Saliva, Urine, Blood, ISF, Tears |
| substrate_class | Textile, PET, PI, Paper, Fiber, Silicon |
| transduction_class | Amperometric, Potentiometric, EIS, Impedimetric |
| recognition_class | Enzyme, Antibody, Aptamer, MIP, SAM |
| application_class | Sports, Clinical, Environmental, Security |

### Step 3: Add to Domain Templates

Edit `ENGINES/expert.py` → `DOMAIN_TEMPLATES` dict:

```python
DOMAIN_TEMPLATES = {
    # ... existing domains ...
    "your_custom_domain": DomainProfile(
        id="your_custom_domain",
        name="Your Custom Domain",
        analyte="...",
        # ... other fields ...
    )
}
```

### Step 4: Test the Domain

```python
from agent import ResearchExpertAgent

agent = ResearchExpertAgent(domain_id="your_custom_domain")
answer = agent.query("Your question here")
print(answer)
```

---

## Domain Metadata Format

All domain profiles are stored as:

```yaml
domain_profile:
  id: string (unique slug)
  name: string (human-readable)
  classification:
    analyte: string
    matrix: string  
    substrate: string
    transduction: string
    recognition: string
    application: string
    fabrication: string (optional)
    collection: string (optional)
  subproblems: list[string] (3-6 key challenges)
  research_gaps: list[string] (underexplored areas)
  landmark_papers: list[string] (key citations)
  state_of_the_art:
    LOD: string
    linear_range: string
    stability: string
    response_time: string
```

---

## Quality Checklist for New Domains

- [ ] ID is unique (no duplicates)
- [ ] All 6 classification fields filled
- [ ] At least 3 sub-problems identified
- [ ] At least 1 research gap identified
- [ ] State-of-the-art metrics included (even if approximate)
- [ ] Domain has been tested with at least one query
