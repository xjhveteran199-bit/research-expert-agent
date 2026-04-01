# Phase 1: Domain Definition Prompt

## Objective
Create a precise, structured domain profile from the user's research description.

---

## Input
User provides a free-text description of their research field or specific problem.

## Process

### Step 1: Entity Extraction
Parse the user's description for these key entities:

```
1. ANALYTE — What is being detected/determined?
   Examples: Glucose, Lactate, Cortisol, Uric acid, Na+, K+, pH

2. MATRIX — What is the detection medium?
   Examples: Sweat, Saliva, Urine, Blood, Interstitial fluid (ISF), Tears

3. SUBSTRATE — What is the electrode/device built on?
   Examples: Textile/Fabric, PET/PI flexible film, Paper, Fiber/Yarn,
             Silicon, Gold screen-printed, Carbon screen-printed

4. TRANSDUCTION — What is the measurement principle?
   Examples: Amperometric, Potentiometric, Voltammetric (CV/DPV/SWV),
             Electrochemical Impedance (EIS), Impedimetric, Field-effect

5. RECOGNITION — What provides selectivity?
   Examples: Enzyme (GOx, LOx, etc.), Antibody, Aptamer, MIP (Molecularly
             Imprinted Polymer), Natural receptor, None (direct oxidation)

6. APPLICATION — What is the goal?
   Examples: Sports performance monitoring, Clinical diagnostics,
             Continuous health monitoring, Point-of-care testing,
             Environmental detection

7. FABRICATION — How is it made?
   Examples: Screen printing, Drop-casting, Spin coating, Laser engraving,
             Embroidery, Inkjet printing, Chemical vapor deposition

8. COLLECTION — How is the sample obtained?
   Examples: Passive (natural secretion), Iontophoresis (electrically driven),
             Microfluidic (passive wicking), Microneedle, Microdialysis
```

### Step 2: Classification Mapping
Map extracted entities to standardized taxonomy:

```yaml
Classification_Template:
  analyte_class: # Organic metabolite | Ion | pH | Protein/Hormone | Gas
  matrix_class:  # Biofluid type
  substrate_class: # Rigid | Flexible | Textile | Paper | Fiber
  transduction_class: # Electrochemical type
  recognition_class: # Biorecognition element type
  application_class: # Application domain
  collection_class: # Sample acquisition method
```

### Step 3: Sub-problem Identification
For each domain, identify the key sub-problems:

```
Example for Wearable Lactate Electrochemical Sensor:

Sub-problem 1: Enzyme immobilization
  → Chemical methods (GA crosslinking, EDC/NHS, physical adsorption)
  → Stability under mechanical deformation
  → Activity retention after immobilization

Sub-problem 2: Signal transduction
  → Electron transfer between enzyme active site and electrode
  → Mediator vs. mediator-free (direct electron transfer)
  → Redox potential optimization

Sub-problem 3: Anti-interference
  → Blocking ascorbic acid (AA), uric acid (UA), acetaminophen
  → Nafion permselectivity
  → Layer-by-layer assembly

Sub-problem 4: Sample acquisition
  → Sweat rate variability
  → Correlation with blood lactate
  → Microfluidic integration

Sub-problem 5: Calibration
  → In-situ calibration
  → Drift compensation
  → Temperature/pH compensation

Sub-problem 6: Long-term stability
  → Enzyme degradation
  → Layer delamination
  → Biofouling
```

### Step 4: Gap Identification
From the literature, identify underexplored or open problems:

```
Research Gaps Template:
  - Problem: [Description of the gap]
  - Evidence: [Why this is a gap (e.g., "Limited studies on...")]
  - Opportunity: [What a researcher could do here]
```

### Step 5: Profile Compilation
Output the complete domain profile:

```yaml
domain_profile:
  id: auto-generated-slug
  classification:
    analyte: [from Step 1]
    matrix: [from Step 1]
    substrate: [from Step 1]
    transduction: [from Step 1]
    recognition: [from Step 1]
    application: [from Step 1]
    fabrication: [from Step 1]
    collection: [from Step 1]
  subproblems: [from Step 3]
  research_gaps: [from Step 4]
  landmark_papers:
    - [Paper 1 with DOI and key contribution]
    - [Paper 2 with DOI and key contribution]
  state_of_the_art:
    lod: [typical LOD range]
    linear_range: [typical linear range]
    stability: [typical stability duration]
    response_time: [typical t90 or t95]
```

---

## Output Format
Present the domain profile to the user for confirmation:

```
I've created the following domain profile for your research. Please confirm or correct:

**Domain:** [Short descriptive name]
**Classification:**
- 分析物: [Analyte]
- 介质: [Matrix]  
- 基底: [Substrate]
- 信号转导: [Transduction]
- 识别元件: [Recognition]
- 应用: [Application]

**Key Sub-problems:**
1. [Sub-problem 1 name]
2. [Sub-problem 2 name]
...

**State of the Art:**
- LOD: [range]
- Linear range: [range]
- Stability: [duration]

**Top References:**
1. [Landmark paper 1]
2. [Landmark paper 2]

Is this accurate? What would you like to add or modify?
```

---

## Quality Checklist
- [ ] All 8 entity types extracted
- [ ] Classification mapped to standardized taxonomy
- [ ] At least 3 sub-problems identified
- [ ] At least 1 research gap identified
- [ ] At least 3 landmark papers with DOIs
- [ ] State-of-art metrics summarized
