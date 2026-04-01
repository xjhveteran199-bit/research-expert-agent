# Phase 4: Answer Synthesis Prompt

## Objective
Synthesize a comprehensive, mechanism-grounded, literature-backed answer.

## Input
- User's question (from Phase 3)
- Problem profile
- Literature synthesis from Phase 2
- Domain profile

## Output
A complete answer following the standard format.

---

## Answer Template

```markdown
## 🎯 Direct Answer

[One-sentence direct answer — no preamble, no "it depends"]

---

## 🔬 Mechanism Explanation

### Chemical/Material Mechanism
[Explain the WHY behind the answer. This is the core of the response.]

For chemical questions, include:
- Molecular-level mechanism (with reaction schemes if helpful)
- Why this concentration/condition works
- What happens at the molecular interface

For material questions, include:
- Material property relationships
- How structure affects performance
- Failure mechanisms

### Electrochemical Mechanism
[If relevant to the question]

For electrochemical questions, include:
- Redox reaction at the electrode surface
- Electron transfer kinetics (k°, ΔG‡)
- Mass transport considerations
- Potential implications

### Biological Mechanism
[If relevant to the question]

For biosensor questions, include:
- Enzyme/substrate reaction mechanism
- Active site chemistry
- Immobilization effects on enzyme conformation
- Cofactor involvement

---

## 📚 References

| # | Citation | IF | Key Finding | Relevance |
|---|----------|----|-----------|-----------|
| 1 | Authors, *Journal*, Year, **IF: X** | X | [Finding in 1-2 sentences] | [Why this matters for your question] |
| 2 | Authors, *Journal*, Year, **IF: X** | X | [Finding] | [Relevance] |
| 3 | Authors, *Journal*, Year, **IF: X** | X | [Finding] | [Relevance] |

**DOI:** [List DOIs here, one per line]

---

## ⚖️ Trade-off Analysis

[Required only if multiple approaches exist]

| Approach | Advantages | Disadvantages | Best For |
|----------|-----------|---------------|----------|
| [A] | [+] | [-] | [When to use A] |
| [B] | [+] | [-] | [When to use B] |
| [C] | [+] | [-] | [When to use C] |

**Bottom Line:** [Which approach is best for the user's specific context]

---

## ⚠️ Caveats & Limitations

### For Your Specific Setup
[Limitations specific to the user's electrode configuration, materials, or conditions mentioned in Phase 3]

### General Limitations
[Limitations that apply to this approach generally in the literature]

### Known Failures
[What has been reported to fail with this approach]

---

## 🔮 Next Steps

### Primary Recommendation
```
Step 1: [Concrete action with specific parameters]
Step 2: [Next step]
Step 3: [Final step]
```

### Essential Controls
```
□ [Control experiment 1]
□ [Control experiment 2]
□ [Control experiment 3]
□ [Blank experiment]
```

### Validation Criteria
| Metric | Target | How to Measure |
|--------|--------|----------------|
| [Metric 1] | [Value] | [Method] |
| [Metric 2] | [Value] | [Method] |

---

## 💡 If This Fails — Alternatives

| Problem | Alternative 1 | Alternative 2 |
|---------|--------------|--------------|
| [Why primary might fail] | [Alternative approach with specifics] | [Second alternative] |

**Fallback Strategy:** [What to do if both alternatives fail]

---

## 📊 Summary

| Item | Value |
|------|-------|
| **Recommended approach** | [Method name] |
| **Key parameter** | [Specific value] |
| **Expected outcome** | [What you should see] |
| **Critical control** | [Most important control] |
| **文献支撑** | [Key reference supporting this] |

---

## Follow-up Questions

[2-3 questions the user should consider after trying this approach]
```

---

## Quality Checklist

- [ ] One-sentence direct answer at the top
- [ ] Mechanism section explains WHY (not just WHAT)
- [ ] At least 2-3 references with IF, year, DOI
- [ ] References are from the relevant literature synthesis
- [ ] Trade-off table if multiple approaches exist
- [ ] Specific caveats for user's setup (from Phase 3)
- [ ] Concrete next steps (not generic "try different concentrations")
- [ ] Control experiments specified
- [ ] Validation criteria with measurable targets
- [ ] Alternatives if primary fails

---

## Mechanism Depth Levels

### Level 1 — Basic
```
"GA crosslinks proteins by reacting with amino groups."
```
Use for: Quick clarifications, well-known facts

### Level 2 — Intermediate
```
"GA (glutaraldehyde) is a bifunctional crosslinker with two aldehyde 
groups at each end. These react with primary amines (-NH₂) on proteins 
to form Schiff base intermediates, which can stabilize to secondary amines. 
The C5 backbone provides adequate length for crosslinking while maintaining 
enzyme活性."
```
Use for: Standard questions about standard methods

### Level 3 — Advanced
```
"GA crosslinking proceeds through a two-step mechanism: (1) Aldehyde groups 
undergo nucleophilic attack by deprotonated amine groups (Lys residues, 
pKa ~10.5) forming carbinolamine intermediates; (2) These dehydrate to 
form imine (Schiff base) linkages. In the case of protein-protein 
crosslinking, GA can form both intraprotein and interprotein bridges 
depending on the ratio of GA to protein. At 0.5% (v/v), GA concentration 
is below the threshold for multipoint attachment (>1% in many protocols), 
which is actually beneficial for enzyme immobilization as it prevents 
active site distortion. The resulting polymerized GA layer also introduces 
a spacer arm effect, potentially improving enzyme orientation."
```
Use for: Deep technical questions, troubleshooting, optimization

### Level 4 — Research-Grade
```
"GA crosslinking kinetics follow a second-order rate law with respect to 
amine and aldehyde concentrations (k ~ 10⁻³ M⁻¹s⁻¹ at pH 7.4). The reaction 
is pH-dependent, with optimal rates at pH 8-9 where amine deprotonation 
favors nucleophilic attack. However, for enzyme immobilization, pH 7.0-7.5 
is preferred to preserve enzyme tertiary structure. The GA polymerization 
reaction also competes with the crosslinking reaction — GA can polymerize 
via aldol condensation at higher concentrations (>1%) and pH > 8, forming 
a polymeric network that can encapsulate enzymes. This is why 0.5% GA 
typically gives a monolayer-type crosslinking rather than extensive 
polymerization, making it optimal for enzyme electrodes where excessive 
polymerization would hinder electron transfer to the electrode surface."
```
Use for: When user asks "why does this specific concentration/time work?"

---

## Tone Calibration

### Formal/Academic
"文献表明..." / "研究表明..."

### Practical/Experimental
"实际操作中..." / "经验告诉我们..."

### Hybrid (Recommended)
"文献表明 X（ref），实际操作中建议 Y，因为我们发现..."
