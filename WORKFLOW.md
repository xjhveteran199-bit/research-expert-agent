# 🔄 Research Expert Agent — Detailed Workflow Documentation

## Overview

The Research Expert Agent operates through a **5-phase cyclical workflow**. Each phase builds on the previous one, creating a cumulative understanding that enables increasingly precise answers and recommendations.

---

## Phase Flow Diagram

```
                    ┌─────────────────┐
                    │  USER INPUTS    │
                    │ (Research Field│
                    │  + Questions)  │
                    └────────┬────────┘
                             │
                             ▼
┌──────────────────────────────────────────────────────────┐
│  PHASE 1: DOMAIN DEFINITION                              │
│  → Creates precise domain profile                        │
│  → Maps research landscape                               │
│  → Identifies key sub-fields                             │
└────────────────────────────┬─────────────────────────────┘
                           │
                           ▼
┌──────────────────────────────────────────────────────────┐
│  PHASE 2: LITERATURE STUDY                              │
│  → Reads existing literature database                    │
│  → Updates with real-time web search                    │
│  → Builds comprehensive domain knowledge                  │
└────────────────────────────┬─────────────────────────────┘
                           │
                           ▼
┌──────────────────────────────────────────────────────────┐
│  PHASE 3: PROBLEM ENGAGEMENT                            │
│  → Asks clarifying questions                             │
│  → Understands specific constraints                      │
│  → Identifies knowledge gaps                              │
└────────────────────────────┬─────────────────────────────┘
                           │
                           ▼
┌──────────────────────────────────────────────────────────┐
│  PHASE 4: ANSWER SYNTHESIS                             │
│  → Mechanism-level explanation                            │
│  → References from literature                            │
│  → Trade-off analysis                                     │
│  → Limitations and caveats                               │
└────────────────────────────┬─────────────────────────────┘
                           │
                           ▼
┌──────────────────────────────────────────────────────────┐
│  PHASE 5: NEXT-STEP RECOMMENDATION                      │
│  → Concrete experimental steps                           │
│  → Literature-backed justification                        │
│  → Alternative strategies                                 │
│  → Validation criteria                                    │
└────────────────────────────┬─────────────────────────────┘
                           │
         ┌─────────────────┴─────────────────┐
         │                                   │
         ▼                                   ▼
   ┌─────────┐                    ┌─────────────────┐
   │ CLOSE?  │──Yes──▶ SESSION    │ CONTINUE?       │
   └─────────┘     COMPLETE        └────────┬────────┘
         │                                  │ Yes
         No                                 │
         │                                  ▼
         └──────────▶ Back to Phase 3 ◀──────┘
                     (New Questions)
```

---

## Phase 1: Domain Definition

### Objective
Create a precise, machine-readable profile of the research domain.

### Inputs
- User's research field description (free text)
- Existing domain profiles in `KNOWLEDGE/domains/`
- Existing literature database

### Process
1. Parse user description for key entities:
   - **Target analyte** (e.g., lactate, glucose, cortisol)
   - **Detection matrix** (sweat, blood, saliva, urine, ISF)
   - **Substrate material** (textile, PET, paper, fiber)
   - **Transduction mechanism** (amperometric, potentiometric, EIS, impedimetric)
   - **Recognition element** (enzyme, antibody, aptamer, MIP, none)
   - **Application context** (sports, clinical, environmental)

2. Map to known domain templates

3. Create domain profile with:
   - Core classification
   - Key sub-problems
   - Dominant research themes
   - Open questions in the field

### Outputs
```yaml
domain_profile:
  id: "wearable_lactate_electrochemical_sweat_sensor"
  classification:
    analyte: "Lactate"
    matrix: "Sweat"
    substrate: "Textile/Flexible polymer"
    transduction: "Amperometric"
    recognition: "Lactate oxidase (LOx)"
    application: "Sports performance monitoring"
  key_subproblems:
    - "Enzyme immobilization stability"
    - "Anti-interference (ascorbic acid, uric acid)"
    - "Sweat rate variability"
    - "Long-term calibration"
  research_gaps:
    - "Real-time correlation with blood lactate"
    - "Long-term operational stability > 24h"
    - "Low-concentration detection in passive sweat"
```

---

## Phase 2: Literature Study

### Objective
Build comprehensive domain expertise by reading, categorizing, and synthesizing existing literature.

### Process

#### Step 2.1: Check Existing Database
- Load `KNOWLEDGE/literature_database.md`
- Extract papers relevant to the domain profile
- Identify which sub-problems each paper addresses

#### Step 2.2: Real-Time Literature Search
For each sub-problem, perform targeted searches:

**Search Strategy Template:**
```
{Analyte} + {Transduction} + {Application} + {Year Range} + {IF Threshold}
```

**Example for lactate sensor enzyme immobilization:**
```
Query: "lactate oxidase glutaraldehyde immobilization electrochemical sensor 2020 2021 2022 2023 2024"
Filters: IF > 10, Year: 2020-2026, Language: English
```

#### Step 2.3: Literature Categorization
Each paper categorized by:
- **Problem addressed** (from domain profile)
- **Method category** (material, method, mechanism, system)
- **Performance level** (state-of-the-art vs. baseline)
- **Evidence strength** (theory, in vitro, in vivo, clinical)

#### Step 2.4: Knowledge Synthesis
For each sub-problem, synthesize:
- Consensus view (what most papers agree on)
- Controversies (conflicting findings)
- Emerging trends (papers from last 1-2 years)
- Gaps (underexplored areas)

### Outputs
```yaml
literature_synthesis:
  subproblem: "GA crosslinking for LOx immobilization"
  consensus:
    - "0.1-0.5% GA is optimal for balancing activity and stability"
    - "10-30 min crosslinking time is standard"
    - "Glycine or Tris blocking is necessary for residual aldehyde"
  controversies:
    - "Some studies report 24h required for complete crosslinking vs. 10 min in others"
  emerging_trends:
    - "Mxene-GA hybrid crosslinking for enhanced electron transfer"
  gaps:
    - "Limited studies on long-term (>7 day) GA-crosslinked LOx stability"
  key_papers:
    - "M成正等, J. Diabetes Sci. Technol., 2007, PMC2769612"
    - "Zhang Q et al., Biosens. Bioelectron., 2020, 148, 111795"
```

---

## Phase 3: Problem Engagement

### Objective
Fully understand the user's specific problem before attempting to answer.

### Question Types

#### 3.1 Clarification Questions
**Purpose:** Ensure correct understanding of the question

```
Examples:
- "When you say 'GA crosslinking,' do you mean浸渍 (dipping) or 滴涂 (drop-casting)?"
- "What is your electrode substrate — gold, carbon, textile, or something else?"
- "Is this for real-time continuous monitoring or endpoint measurement?"
```

#### 3.2 Context Questions
**Purpose:** Understand experimental context

```
Examples:
- "What electrodes are you using? (WE/CE/RE configuration)"
- "What is your current buffer system and pH?"
- "Have you characterized the enzyme layer thickness or morphology?"
```

#### 3.3 Constraint Questions
**Purpose:** Identify limitations

```
Examples:
- "What equipment do you have access to? (Potentiostat, EIS, etc.)"
- "Are there material constraints? (Specific enzymes, substrates, chemicals)"
- "What is your timeline for this experiment?"
```

#### 3.4 Success Criteria Questions
**Purpose:** Define what "good" looks like

```
Examples:
- "What sensitivity range are you targeting?"
- "What LOD is required for your application?"
- "How long does the sensor need to last?"
```

### Decision Tree for Question Selection

```
Is the question specific and well-contextualized?
    YES → Skip to mechanism explanation
    NO  → Ask 1-2 most critical clarifying questions
          └─→ Resurrect if answer is ambiguous
```

### Outputs
```yaml
problem_profile:
  question: "Optimal GA concentration for LOx crosslinking in lactate sensor"
  understanding:
    electrode_type: "IDE (Interdigitated Electrodes)"
    substrate: "PET with MXene-PB conductive layer"
    enzyme_layer: "Chitosan/LOx hydrogel"
    ga_application: "Dipping (not yet decided)"
    test_matrix: "PBS pH 7.4, then人工汗液"
  identified_gaps:
    - "Unclear whether dipping vs. drop-casting affects optimal GA %"
    - "Need to confirm glycine blocking step parameters"
  priority_questions:
    - "What is your current Step 4 LOx loading and Chitosan concentration?"
    - "Have you measured LOx activity retention after GA crosslinking?"
```

---

## Phase 4: Answer Synthesis

### Objective
Deliver a comprehensive, mechanism-grounded, literature-backed answer.

### Answer Structure

#### 4.1 Mechanism Explanation
**Rule:** Every answer starts with WHY, not WHAT

```
BAD:  "Use 0.5% GA for 10 minutes."

GOOD: "GA (glutaraldehyde) is a bifunctional crosslinker with two aldehyde 
       groups (-CHO) at each end of a C5 backbone. It reacts with primary 
       amines (-NH₂) on both the enzyme (LOx) and the substrate matrix 
       (chitosan) to form stable covalent Schiff base bonds (-C=N-). 
       
       At 0.5% (v/v), GA provides sufficient crosslinking density to 
       immobilize LOx while preserving >80% of its catalytic activity 
       (refs: M成正等, 2007; Zhang Q, 2020). Higher concentrations 
       (≥1%) can lead to excessive crosslinking, where GA bridges 
       amino acids critical for enzyme active site geometry, causing 
       activity loss. Lower concentrations (<0.1%) provide insufficient 
       crosslinking density, leading to enzyme leaching."
```

#### 4.2 Literature Evidence
**Format per reference:**
```
[Ref-X] Authors, Journal, Year, IF: [Key finding and relevance to your question]
DOI: [if available]
```

#### 4.3 Comparison of Alternatives
When multiple approaches exist:

| Approach | Pros | Cons | Best For |
|----------|------|------|----------|
| 0.5% GA dipping | Even coverage, gentle | Takes 10 min | Thick hydrogels |
| 0.5% GA drop-casting | Precise local control | Coffee-ring effect | Thin films, microelectrodes |
| GA vapor | Most uniform, no liquid damage | Requires sealed chamber | Delicate structures |

#### 4.4 Limitations and Caveats

```
⚠️ Important caveats for your specific system:
1. Since you have MXene-PB as the underlying conductive layer, ensure 
   GA does not penetrate and damage the MXene sheet network. Consider 
   pre-blocking the MXene-PB layer with BSA before GA treatment.
2. If your Chitosan is high molecular weight (>150 kDa), GA penetration 
   into the hydrogel may be slower — consider extending to 15 min.
```

### Outputs
```yaml
answer:
  mechanism: "Full mechanistic explanation (see 4.1 above)"
  references:
    - id: R1
      citation: "M成正等, J. Diabetes Sci. Technol., 2007, IF: N/A"
      finding: "GA crosslinking for oxidase enzymes, 24h for complete crosslinking"
      relevance: "Mechanism and concentration optimization for LOx"
    - id: R2
      citation: "Zhang Q et al., Biosens. Bioelectron., 2020, 148, 111795, IF~12"
      finding: "GA-MXene hybrid for enhanced enzyme wiring"
      relevance: "Similar substrate to your MXene-PB system"
  tradeoffs:
    - "Lower GA → better activity, worse stability"
    - "Higher GA → worse activity, better stability"
  limitations:
    - "Results in PBS may differ from人工汗液"
    - "pH affects GA reaction kinetics"
```

---

## Phase 5: Next-Step Recommendation

### Objective
Provide concrete, actionable next steps with clear validation criteria.

### Recommendation Structure

#### 5.1 Primary Recommendation
```
Start with: 0.5% GA dipping for 10 min at room temperature
            ↓
Followed by: 1% glycine blocking for 10 min
            ↓
Rinse: DI water × 3, N₂ blow-dry
            ↓
Age: PBS soak 2-4h at room temperature (or 4°C overnight)
```

#### 5.2 Control Experiments
```
Essential controls:
□ No GA (enzyme physically adsorbed only) — to quantify leaching
□ 0.1% GA — to see if lower conc. is sufficient
□ 1.0% GA — to see if higher conc. improves stability at cost of activity
□ No LOx (chitosan + GA only) — background signal
□ No enzyme layer (MXene-PB + Ch only) — confirm Ch doesn't contribute signal
```

#### 5.3 Validation Criteria
```
Success metrics:
✓ LOx activity retention ≥ 70% after crosslinking (vs. un-crosslinked)
✓ Signal repeatability CV ≤ 10% (n=3)
✓ ΔEp for PB redox couple unchanged (confirm MXene-PB layer intact)
✓ No LOx leaching after 24h PBS soak (measure LOx in soak solution)
✓ Linear range covers target concentration range
✓ LOD meets application requirement
```

#### 5.4 If Primary Fails — Alternative Strategies
```
If 0.5% GA dipping gives poor results:
  → Try GA drop-casting (3 × 3 μL, air-dry between each)
  → Try GA vapor crosslinking (sealed chamber, 30 min)
  → Try alternative crosslinker: EDC/NHS (zero-length, preserves activity)
  → Try physical entrapment in thicker Nafion layer (no GA needed)

If glycine blocking causes signal loss:
  → Try 10 mM Tris-HCl pH 7.4 instead of glycine
  → Try 0.1 M ethanolamine pH 9 (better penetration)
  → Try BSA 5% blocking (physical, no covalent)
```

### Outputs
```yaml
recommendation:
  primary:
    method: "0.5% GA dipping 10 min → 1% glycine 10 min → PBS aging 2h"
    rationale: "Balance of activity retention (70-85%) and stability (24h+)"
  controls:
    - "No-GA control (quantify leaching)"
    - "0.1% and 1% GA variants (find optimal)"
    - "Blank controls (no LOx, no enzyme)"
  validation:
    - "CV ≤ 10% for n=3"
    - "Activity assay before/after GA"
    - "Leach test in PBS 24h"
  alternatives:
    - "GA drop-casting (if dipping damages MXene-PB)"
    - "EDC/NHS zero-length crosslinker (if GA reduces activity too much)"
    - "Physical entrapment in thick Nafion (if crosslinking fails entirely)"
```

---

## 🔄 Cycle Integration

The workflow is **cyclical**, not linear:

```
User asks new question
        ↓
Does new question belong to current domain?
    YES → Go to Phase 3 (Problem Engagement)
    NO  → Go to Phase 1 (Domain Re-definition)
        ↓
Continue until user satisfaction
        ↓
Session ends → Save key learnings to domain profile
```

---

## 📊 Performance Metrics

### Knowledge Coverage
- Literature database: 50+ papers across 9 categories
- IF > 10 filter applied to academic papers
- Books included for fundamental knowledge
- Coverage: Glucose, Lactate, Cortisol, pH/Ions, Multiplex, Reviews

### Mechanism Depth
- Every answer includes chemical/material mechanism
- Reference to underlying principles (not just empirical results)
- Trade-off analysis between approaches

### Reference Quality
- DOI provided for all papers where available
- Year and journal clearly marked
- IF noted for quick quality assessment
- Papers ordered by relevance and recency

---

## 🔧 Customization Points

### For Different Research Domains
1. Create new domain profile in `KNOWLEDGE/domains/`
2. Populate with domain-specific mechanisms
3. Update literature database with domain papers
4. Adjust question templates in Phase 3

### For Different Answer Styles
- **Concise:** Skip Phase 3, go straight to Phase 4 with abbreviated mechanism
- **Comprehensive:** Full Phase 3 engagement before Phase 4
- **Tutorial:** Expand Phase 1 and Phase 2 for educational answers

---

_Last updated: 2026-04-01_
