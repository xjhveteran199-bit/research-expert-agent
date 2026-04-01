# Phase 5: Next-Step Recommendation Prompt

## Objective
Provide concrete, actionable, literature-backed next steps for the user's experiment.

---

## Output Structure

### 1. Primary Recommendation

```
**Recommended Approach:** [Name]
**Key Parameters:** [Specific values]
**Expected Outcome:** [What you should observe]
```

### 2. Step-by-Step Protocol

```markdown
**Step 1:** [Action] — [Specific parameters]
**Step 2:** [Action] — [Specific parameters]
**Step 3:** [Action] — [Specific parameters]
```

### 3. Essential Controls

Every next-step recommendation must include control experiments:

```
□ Control 1: [Description] — [What it validates]
□ Control 2: [Description] — [What it validates]
□ Control 3: [Description] — [What it validates]
□ Blank: [Description] — [What it validates]
```

### 4. Validation Criteria

| Metric | Target Value | How to Measure |
|--------|-------------|----------------|
| [Param 1] | [Value] | [Method] |
| [Param 2] | [Value] | [Method] |

### 5. If Primary Fails — Alternatives

| Failure Mode | Alternative 1 | Alternative 2 |
|-------------|--------------|--------------|
| [What goes wrong] | [Alternative with specifics] | [Second option] |

### 6. Literature Justification

```
文献支撑:
• [Paper 1]: [Key finding relevant to recommendation]
• [Paper 2]: [Key finding]
```

---

## Action Words (Do's)

Use specific action verbs:

| Instead of... | Use... |
|--------------|--------|
| "consider trying" | **Use** |
| "might want to" | **Apply** |
| "it would be good to" | **Measure** |
| "maybe" | **Definitely start with** |
| "try different X" | **Try X at Y concentration** |

---

## Action Words (Don'ts)

Avoid vague language:

| Avoid... | Why... |
|----------|--------|
| "try some variations" | Unclear what to do |
| "might work" | No confidence level |
| "consider" | Not actionable |
| "in general" | Too broad |

---

## Concentration/Parameter Templates

### GA Crosslinking
```
Start with: 0.5% (v/v) GA, 10 min, room temperature
Variants to try:
  - 0.1% GA (if activity too low)
  - 1.0% GA (if stability insufficient)
  - 24h incubation (for complete crosslinking)
```

### Enzyme Loading
```
Standard: 5 mg/mL LOx
Variants:
  - 2 mg/mL (if signal saturates too quickly)
  - 10 mg/mL (if signal too weak)
  - With 2% Chitosan
```

### Blocking Agents
```
GA residual blocking:
  - 1% glycine (10 min) — standard
  - 10 mM Tris-HCl pH 7.4 — alternative
  - 0.5% BSA — physical blocking
```

---

## Validation Criteria Template

For each experiment type:

### Electrochemical Validation
```
✓ CV: ΔEp < 100 mV (surface-confined)
✓ CV: Ipa/Ipc ≈ 1 (reversible)
✓ EIS: Rct within expected range
✓ Background: Stable over 5 consecutive scans
```

### Sensor Performance
```
✓ Sensitivity: [Value] within literature range
✓ LOD: [Value] meets application requirement
✓ Linear range: Covers target concentration range
✓ Response time: t90 < [X] seconds
```

### Stability
```
✓ 24h PBS soak: Signal retention ≥ 80%
✓ Temperature cycling: Signal stable
✓ Mechanical flexing: Signal unchanged
```

---

## Alternatives by Problem Type

### If GA Crosslinking Fails

| Problem | Alternative 1 | Alternative 2 |
|---------|--------------|--------------|
| Activity too low | EDC/NHS zero-length crosslinker | Physical entrapment in thick Nafion |
| Leaching still occurs | Increase GA to 1% + longer time | Try GA vapor crosslinking |
| MXene-PB damaged | Pre-block MXene with BSA | Use EDC/NHS instead |

### If Anti-Interference Fails

| Problem | Alternative 1 | Alternative 2 |
|---------|--------------|--------------|
| AA still interferes | Increase Nafion to 1% | Add outer BSA blocking layer |
| Signal too low | Reduce Nafion to 0.25% | Use poly(ophenylenediamine) layer |
| pH sensitivity | Add pH compensation algorithm | Buffer in sweat collection |

---

## Follow-Up Questions Template

After providing recommendations:

```
After you try this, please check:

1. [Specific observation to look for]
2. [What to measure next]
3. [When to consider alternatives]

Expected timeline:
  - Try today: Steps 1-3
  - Measure tomorrow: Validation
  - By [date]: Decision point
```

---

## Quality Checklist

- [ ] Primary recommendation is specific (not "try X")
- [ ] Parameters are quantified (concentration, time, temperature)
- [ ] At least 3 control experiments listed
- [ ] Validation criteria are measurable
- [ ] At least 2 alternatives if primary fails
- [ ] Literature justification provided
- [ ] Timeline/expectations set
- [ ] Follow-up questions suggested
