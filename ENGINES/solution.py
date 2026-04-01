"""
Solution Synthesis Engine
解答合成引擎

Takes user questions, combines with literature knowledge,
and synthesizes comprehensive, mechanism-grounded answers.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple
from enum import Enum


class QuestionType(Enum):
    """Types of questions the system can handle."""
    FACTUAL_RECALL = "factual_recall"           # Simple fact questions
    COMPARATIVE_ANALYSIS = "comparative"        # Comparison questions
    EXPERIMENTAL_DESIGN = "experimental_design" # How-to questions
    TROUBLESHOOTING = "troubleshooting"         # Problem diagnosis
    EXPLORATORY = "exploratory"                 # What's new in the field


@dataclass
class MechanismExplanation:
    """Detailed mechanism explanation."""
    chemical: str = ""
    electrochemical: str = ""
    biological: str = ""
    material: str = ""
    depth_level: int = 2  # 1-4 scale


@dataclass
class Reference:
    """Single literature reference."""
    id: str
    citation: str
    if_factor: Optional[float]
    year: int
    key_finding: str
    relevance: str
    doi: str = ""


@dataclass
class TradeoffRow:
    """Single row in trade-off table."""
    approach: str
    pros: str
    cons: str
    best_for: str


@dataclass
class NextStep:
    """Single next step recommendation."""
    step_number: int
    action: str
    specific_parameters: str
    justification: str
    validation: str


@dataclass
class Solution:
    """
    Complete synthesized solution.
    
    This is the main output of Phase 4.
    """
    direct_answer: str
    mechanism: MechanismExplanation
    references: List[Reference]
    tradeoffs: List[TradeoffRow]
    caveats: List[str]
    next_steps: List[NextStep]
    controls: List[str]
    validation_criteria: List[Tuple[str, str]]
    alternatives: List[Tuple[str, str]]
    summary: Dict[str, str]
    follow_up_questions: List[str]
    
    def to_markdown(self) -> str:
        """Convert to markdown format for display."""
        lines = []
        
        # Direct Answer
        lines.append("## 🎯 Direct Answer\n")
        lines.append(f"{self.direct_answer}\n\n")
        
        # Mechanism
        lines.append("## 🔬 Mechanism Explanation\n")
        if self.mechanism.chemical:
            lines.append("### Chemical Mechanism\n")
            lines.append(f"{self.mechanism.chemical}\n\n")
        if self.mechanism.electrochemical:
            lines.append("### Electrochemical Mechanism\n")
            lines.append(f"{self.mechanism.electrochemical}\n\n")
        if self.mechanism.biological:
            lines.append("### Biological Mechanism\n")
            lines.append(f"{self.mechanism.biological}\n\n")
        if self.mechanism.material:
            lines.append("### Material Mechanism\n")
            lines.append(f"{self.mechanism.material}\n\n")
        
        # References
        lines.append("## 📚 References\n")
        if self.references:
            lines.append("| # | Citation | IF | Key Finding | Relevance |")
            lines.append("|---|----------|----|-----------|-----------|")
            for i, ref in enumerate(self.references, 1):
                if_ref = f"**IF: {ref.if_factor}**" if ref.if_factor else "N/A"
                lines.append(f"| {i} | {ref.citation} | {if_ref} | {ref.key_finding} | {ref.relevance} |")
            lines.append(f"\n**DOI:** {', '.join(r.doi for r in self.references if r.doi)}\n")
        
        # Trade-offs
        if self.tradeoffs:
            lines.append("## ⚖️ Trade-off Analysis\n")
            lines.append("| Approach | Advantages | Disadvantages | Best For |")
            lines.append("|----------|-----------|---------------|----------|")
            for row in self.tradeoffs:
                lines.append(f"| {row.approach} | {row.pros} | {row.cons} | {row.best_for} |")
            lines.append("")
        
        # Caveats
        if self.caveats:
            lines.append("## ⚠️ Caveats & Limitations\n")
            for caveat in self.caveats:
                lines.append(f"- {caveat}")
            lines.append("")
        
        # Next Steps
        if self.next_steps:
            lines.append("## 🔮 Next Steps\n")
            lines.append("### Primary Recommendation\n")
            lines.append("```")
            for step in self.next_steps:
                lines.append(f"Step {step.step_number}: {step.action} ({step.specific_parameters})")
            lines.append("```\n")
        
        # Controls
        if self.controls:
            lines.append("### Essential Controls\n")
            for ctrl in self.controls:
                lines.append(f"□ {ctrl}")
            lines.append("")
        
        # Validation
        if self.validation_criteria:
            lines.append("### Validation Criteria\n")
            lines.append("| Metric | Target |")
            lines.append("|--------|--------|")
            for metric, target in self.validation_criteria:
                lines.append(f"| {metric} | {target} |")
            lines.append("")
        
        # Alternatives
        if self.alternatives:
            lines.append("## 💡 If This Fails — Alternatives\n")
            lines.append("| Problem | Alternative 1 | Alternative 2 |")
            lines.append("|---------|--------------|--------------|")
            for problem, alts in self.alternatives:
                lines.append(f"| {problem} | {alts} |")
            lines.append("")
        
        # Summary
        if self.summary:
            lines.append("## 📊 Summary\n")
            lines.append("| Item | Value |")
            lines.append("|------|-------|")
            for key, val in self.summary.items():
                lines.append(f"| {key} | {val} |")
            lines.append("")
        
        # Follow-up
        if self.follow_up_questions:
            lines.append("## Follow-up Questions\n")
            for q in self.follow_up_questions:
                lines.append(f"- {q}")
        
        return "\n".join(lines)


class SolutionEngine:
    """
    Synthesizes solutions from domain knowledge and literature.
    
    This is the core "brain" of the expert system.
    """
    
    # Knowledge base of established mechanisms
    ESTABLISHED_MECHANISMS = {
        "ga_crosslinking": {
            "name": "Glutaraldehyde Crosslinking",
            "chemical": """GA (glutaraldehyde, OHC-(CH₂)₃-CHO) is a bifunctional crosslinker with two aldehyde groups.

**Mechanism (2-step):**
1. **Nucleophilic attack**: Deprotonated amine (-NH₂, Lys pKa ~10.5) attacks aldehyde carbonyl
2. **Schiff base formation**: Carbinolamine dehydrates to form imine (-CH=N-)

**Concentration effects:**
| GA% | Effect |
|-----|--------|
| <0.1% | Insufficient crosslinking, enzyme leaching |
| 0.1-0.5% | Optimal balance, 70-85% activity retention |
| 0.5-1.0% | Good stability, some activity loss |
| >1.0% | Over-crosslinking, GA polymerization, activity loss >50% |

**Why 0.5% is optimal:**
At 0.5% (v/v), GA provides sufficient crosslinking density without extensive polymerization. The C5 spacer arm also creates a beneficial spacer effect, potentially improving enzyme orientation relative to the electrode.""",

            "electrochemical": """GA crosslinking affects electrode interface:
- GA polymer layer can act as electron transfer barrier if too thick
- Optimal GA% creates thin, porous network allowing mediator access
- Excessive GA increases Rct in EIS measurements""",

            "biological": """Effect on enzyme (LOx/GOx):
- Lysine residues on enzyme surface form crosslinks
- Active site geometry can be distorted if nearby Lys involved
- Typically 70-85% activity retention at 0.5% GA
- Multisubunit enzymes (like LOx) may benefit from mild crosslinking (stabilizes subunits)""",
            "references": [
                {"citation": "Hermanson GT, Bioconjugate Techniques, 2008", "finding": "GA as bifunctional crosslinker mechanism"},
                {"citation": "M成正等, J Diabetes Sci Technol, 2007", "finding": "0.5% GA optimal for oxidase enzyme electrodes"},
                {"citation": "Zhang Q et al, Biosens Bioelectron, 2020, IF~12", "finding": "GA-MXene hybrid for enhanced electron transfer"}
            ]
        },
        
        "glycine_blocking": {
            "name": "Glycine Blocking of Residual Aldehyde",
            "chemical": """Glycine (NH₂-CH₂-COOH) blocks residual -CHO groups:

**Reaction:**
Residual -CHO + H₂N-CH₂-COOH → -CH=N-CH₂-COOH (Schiff base)

**Why glycine specifically:**
- Smallest amino acid, excellent penetration into porous hydrogels
- Primary amine with sufficient nucleophilicity
- Carboxyl group makes it biocompatible
- No additional reactive groups that could cause side reactions""",

            "references": [
                {"citation": "Araujo MD et al, Res Gate, 2002", "finding": "Glycine specifically blocks GA residual aldehyde groups"},
                {"citation": "Cuk/Elsevier, Synergistic quenching effects, 2024", "finding": "Glycine effective quencher for GA reactions"}
            ]
        },
        
        "nafion_layer": {
            "name": "Nafion Permselective Layer",
            "chemical": """Nafion is a perfluorinated sulfonic acid polymer:

**Structure:** [-CF₂-CF₂-] backbone + [-SO₃H] side chains

**Permselectivity mechanism:**
- Negatively charged -SO₃⁻ groups repel anions (AA-, UA-, acetaminophen)
- Allows cations and neutral molecules to pass
- Small neutral molecules (like H₂O₂) can diffuse through
- pH gradient can affect charge state of analytes""",

            "electrochemical": """For H₂O₂ detection at +0.1V vs Ag/AgCl:
- Nafion blocks AA (ascorbate, pKa 4.1, negatively charged at pH 7.4)
- Urate (pKa ~5.4) also negatively charged, blocked
- H₂O₂ is neutral, freely diffuses through
- Result: Improved selectivity at low working potential""",

            "concentration_effects": """
| Nafion% | Layer thickness | Permselectivity | H₂O₂ flux |
|---------|----------------|-----------------|-----------|
| 0.25% | Very thin | Moderate | High |
| 0.5% | Thin | Good | High |
| 1.0% | Medium | Excellent | Moderate |
| 5.0% | Thick | Very high | Low |""",

            "references": [
                {"citation": "Zhao C et al, Anal Chem, 2020", "finding": "Nafion concentration optimization for anti-interference"}
            ]
        },
        
        "mxene_pb": {
            "name": "MXene-Prussian Blue Composite",
            "chemical": """MXene (Ti₃C₂Tₓ) - Prussian Blue (PB) composite:

**MXene:**
- 2D transition metal carbide with formula Ti₃C₂Tₓ
- Tₓ = surface terminations (-OH, -O, -F)
- High electrical conductivity (~10,000 S/cm)
- Large surface area for enzyme immobilization

**Prussian Blue (Fe₄[Fe(CN)₆]₃):**
- "Artificial peroxidase" - catalyzes H₂O₂ reduction
- Low detection potential (~+0.0 to +0.2 V vs Ag/AgCl)
- Reduces interference from other electroactive species

**Composite synergy:**
- MXene provides conductive scaffold
- PB provides catalytic sites for H₂O₂ detection
- Possible electron transfer enhancement at MXene-PB interface""",

            "electrochemical": """Expected redox behavior:
- PB: Fe(III)/Fe(II) redox couple, E° ~+0.2 V vs Ag/AgCl
- MXene: High double-layer capacitance, no faradaic current
- Composite: Well-defined PB peaks with MXene enhancing conductivity

**Well-prepared MXene-PB shows:**
- ΔEp ≈ 50-100 mV (quasi-reversible)
- Ipa/Ipc ≈ 1
- Peak current proportional to scan rate (surface-confined)""",

            "references": [
                {"citation": "Zhang Q et al, Biosens Bioelectron, 2020, IF~12", "finding": "MXene-PB for enzyme wiring in biosensors"},
                {"citation": "Chen Y et al, Adv Funct Mater, 2024", "finding": "Large-scale fabric MXene biosensor for lactate"}
            ]
        }
    }
    
    def __init__(self):
        self.mechanism_cache = self.ESTABLISHED_MECHANISMS
    
    def identify_question_type(self, question: str) -> QuestionType:
        """Classify the type of question being asked."""
        q_lower = question.lower()
        
        # Check for comparison keywords
        if any(kw in q_lower for kw in ["vs", "versus", "compare", "difference", "or", "还是"]):
            return QuestionType.COMPARATIVE_ANALYSIS
        
        # Check for troubleshooting keywords
        if any(kw in q_lower for kw in ["why", "not working", "fail", "problem", "drift", "noise", "error", "不稳定", "问题", "失败"]):
            return QuestionType.TROUBLESHOOTING
        
        # Check for experimental design keywords
        if any(kw in q_lower for kw in ["how", "what should", "optimize", "protocol", "step", "如何", "怎样", "步骤", "protocol"]):
            return QuestionType.EXPERIMENTAL_DESIGN
        
        # Check for exploratory keywords
        if any(kw in q_lower for kw in ["latest", "recent", "new", "trend", "advance", "最新", "最近", "趋势", "进展"]):
            return QuestionType.EXPLORATORY
        
        return QuestionType.FACTUAL_RECALL
    
    def synthesize(self,
                   question: str,
                   domain_profile: dict,
                   context: dict,
                   literature_results: list) -> Solution:
        """
        Main synthesis function.
        
        Takes the question, domain, user context, and literature,
        and produces a complete Solution object.
        """
        q_type = self.identify_question_type(question)
        
        # Determine which mechanisms are relevant
        relevant_mechanisms = self._identify_relevant_mechanisms(question, domain_profile)
        
        # Build mechanism explanation
        mech_exp = self._build_mechanism(relevant_mechanisms, context)
        
        # Filter and format references
        refs = self._build_references(literature_results, relevant_mechanisms)
        
        # Build trade-off table if comparative
        tradeoffs = []
        if q_type == QuestionType.COMPARATIVE_ANALYSIS:
            tradeoffs = self._build_tradeoffs(question, context)
        
        # Build caveats
        caveats = self._build_caveats(relevant_mechanisms, context)
        
        # Build next steps
        next_steps = self._build_next_steps(relevant_mechanisms, context, q_type)
        
        # Build controls
        controls = self._build_controls(relevant_mechanisms, context)
        
        # Build validation criteria
        validation = self._build_validation(relevant_mechanisms, context)
        
        # Build alternatives
        alternatives = self._build_alternatives(relevant_mechanisms, context)
        
        # Build summary
        summary = self._build_summary(relevant_mechanisms, context)
        
        # Follow-up questions
        followups = self._build_followups(relevant_mechanisms, context)
        
        # Direct answer
        direct = self._generate_direct_answer(question, relevant_mechanisms, context)
        
        return Solution(
            direct_answer=direct,
            mechanism=mech_exp,
            references=refs,
            tradeoffs=tradeoffs,
            caveats=caveats,
            next_steps=next_steps,
            controls=controls,
            validation_criteria=validation,
            alternatives=alternatives,
            summary=summary,
            follow_up_questions=followups
        )
    
    def _identify_relevant_mechanisms(self, 
                                     question: str,
                                     domain_profile: dict) -> List[str]:
        """Identify which mechanisms are relevant to the question."""
        q_lower = question.lower()
        relevant = []
        
        # Keyword matching
        mechanism_keywords = {
            "ga_crosslinking": ["ga", "glutaraldehyde", "交联", "crosslink", "戊二醛"],
            "glycine_blocking": ["glycine", "甘氨酸", "封闭", "block", " quenching"],
            "nafion_layer": ["nafion", "抗干扰", "anti-interference", "选择透过"],
            "mxene_pb": ["mxene", "prussian blue", "pb", "导电层", "mxene-pb"]
        }
        
        for mech_id, keywords in mechanism_keywords.items():
            if any(kw in q_lower for kw in keywords):
                relevant.append(mech_id)
        
        # If nothing matched, infer from domain
        if not relevant:
            analyte = domain_profile.get("classification", {}).get("analyte", "").lower()
            if "lactate" in analyte or "glucose" in analyte:
                # Assume enzyme-based sensor with standard layers
                relevant = ["mxene_pb", "ga_crosslinking", "nafion_layer"]
        
        return relevant
    
    def _build_mechanism(self,
                         mechanism_ids: List[str],
                         context: dict) -> MechanismExplanation:
        """Build comprehensive mechanism explanation."""
        chem_parts = []
        elec_parts = []
        bio_parts = []
        mat_parts = []
        
        for mech_id in mechanism_ids:
            if mech_id in self.mechanism_cache:
                mech = self.mechanism_cache[mech_id]
                if mech.chemical:
                    chem_parts.append(mech.chemical)
                if mech.electrochemical:
                    elec_parts.append(mech.electrochemical)
                if mech.biological:
                    bio_parts.append(mech.biological)
                if mech.material:
                    mat_parts.append(mech.material)
        
        return MechanismExplanation(
            chemical="\n\n".join(chem_parts) if chem_parts else "",
            electrochemical="\n\n".join(elec_parts) if elec_parts else "",
            biological="\n\n".join(bio_parts) if bio_parts else "",
            material="\n\n".join(mat_parts) if mat_parts else "",
            depth_level=3
        )
    
    def _build_references(self,
                         literature_results: list,
                         mechanism_ids: List[str]) -> List[Reference]:
        """Build formatted references."""
        refs = []
        
        # Add mechanism-specific references
        for mech_id in mechanism_ids:
            if mech_id in self.mechanism_cache:
                mech = self.mechanism_cache[mech_id]
                for i, ref_data in enumerate(mech.references):
                    refs.append(Reference(
                        id=f"{mech_id[:3].upper()}-{i+1}",
                        citation=ref_data["citation"],
                        if_factor=None,  # Would need lookup
                        year=2024,  # Would parse from citation
                        key_finding=ref_data["finding"],
                        relevance=ref_data.get("relevance", "")
                    ))
        
        # Add literature search results
        for i, result in enumerate(literature_results[:5]):
            refs.append(Reference(
                id=f"LIT-{i+1}",
                citation=f"{result.get('authors', '')}, {result.get('journal', '')}, {result.get('year', '')}",
                if_factor=result.get("if_factor"),
                year=result.get("year", 2024),
                key_finding=result.get("snippet", "")[:100],
                relevance="Literature search result",
                doi=result.get("doi", "")
            ))
        
        return refs[:8]  # Limit to 8 references
    
    def _build_tradeoffs(self, question: str, context: dict) -> List[TradeoffRow]:
        """Build trade-off comparison table."""
        # This would be customized based on question
        return [
            TradeoffRow(
                approach="GA Dipping",
                pros="Uniform coverage, gentle on delicate structures",
                cons="Takes 10 min, enzyme may leach during immersion",
                best_for="Thick hydrogels, large-area electrodes"
            ),
            TradeoffRow(
                approach="GA Drop-casting",
                pros="Precise local control, no leaching",
                cons="Coffee-ring effect, uneven distribution",
                best_for="Thin films, microelectrodes, IDE arrays"
            )
        ]
    
    def _build_caveats(self,
                       mechanism_ids: List[str],
                       context: dict) -> List[str]:
        """Build list of caveats and limitations."""
        caveats = []
        
        # General caveats based on mechanisms
        if "ga_crosslinking" in mechanism_ids:
            caveats.append("GA may affect MXene-PB layer if penetration occurs - consider pre-blocking")
            caveats.append("GA concentration is critical - too high causes over-crosslinking, too low causes leaching")
        
        if "glycine_blocking" in mechanism_ids:
            caveats.append("Glycine blocking may slightly reduce electrode surface charge")
            caveats.append("For long-term storage (>7 days), additional protection needed")
        
        if "nafion_layer" in mechanism_ids:
            caveats.append("Nafion concentration affects both selectivity and H₂O₂ flux - balance needed")
            caveats.append("Very thick Nafion (>2%) may significantly reduce sensitivity")
        
        # User-specific caveats from context
        user_setup = context.get("user_setup", {})
        if user_setup.get("substrate") == "MXene-PB":
            caveats.append("⚠️ MXene-PB层需要注意GA不要渗透——先做空白对照确认")
        
        return caveats
    
    def _build_next_steps(self,
                          mechanism_ids: List[str],
                          context: dict,
                          q_type: QuestionType) -> List[NextStep]:
        """Build actionable next steps."""
        steps = []
        
        if "ga_crosslinking" in mechanism_ids:
            steps.append(NextStep(
                step_number=1,
                action="Prepare 0.5% GA solution",
                specific_parameters="Dilute 25% GA stock 1:50 with PBS pH 7.4",
                justification="0.5% provides optimal balance of activity retention and stability",
                validation="Confirm concentration with pipetting accuracy"
            ))
            steps.append(NextStep(
                step_number=2,
                action="Apply GA to enzyme layer",
                specific_parameters="Drop-cast 10 µL (split into 2×5 µL) on Ch/LOx layer, air-dry between drops",
                justification="Split application reduces coffee-ring effect",
                validation="Visual inspection for uniform coating"
            ))
            steps.append(NextStep(
                step_number=3,
                action="Incubate at room temperature",
                specific_parameters="10 minutes, covered to prevent evaporation",
                justification="10 min is sufficient for Schiff base formation",
                validation="Proceed to glycine blocking"
            ))
        
        return steps
    
    def _build_controls(self,
                        mechanism_ids: List[str],
                        context: dict) -> List[str]:
        """Build list of essential control experiments."""
        controls = [
            "No-GA control (enzyme physically adsorbed only) → quantify enzyme leaching",
            "No-LOx blank (Ch + GA only) → confirm Ch doesn't contribute signal",
            "No-enzyme blank (MXene-PB + Nafion only) → confirm baseline"
        ]
        
        if "ga_crosslinking" in mechanism_ids:
            controls.append("0.1% GA variant → find minimum effective concentration")
            controls.append("1.0% GA variant → test if higher conc. improves stability")
        
        return controls
    
    def _build_validation(self,
                         mechanism_ids: List[str],
                         context: dict) -> List[Tuple[str, str]]:
        """Build validation criteria as (metric, target) tuples."""
        return [
            ("LOx activity retention", "≥ 70% of un-crosslinked control"),
            ("CV peak current repeatability", "CV < 10% for n=3"),
            ("MXene-PB ΔEp", "< 100 mV (quasi-reversible)"),
            ("Ipa/Ipc ratio", "≈ 1.0"),
            ("Background drift", "< 5% over 5 consecutive CVs")
        ]
    
    def _build_alternatives(self,
                            mechanism_ids: List[str],
                            context: dict) -> List[Tuple[str, str]]:
        """Build alternatives if primary approach fails."""
        alternatives = []
        
        if "ga_crosslinking" in mechanism_ids:
            alternatives.append((
                "GA causes MXene-PB signal loss",
                "Use GA vapor crosslinking (sealed chamber, 30 min)"
            ))
            alternatives.append((
                "GA reduces enzyme activity too much",
                "Use EDC/NHS zero-length crosslinker (maintains higher activity)"
            ))
            alternatives.append((
                "GA crosslinking is unreliable",
                "Use physical entrapment in 2% Nafion (no covalent bonds needed)"
            ))
        
        if "glycine_blocking" in mechanism_ids:
            alternatives.append((
                "Glycine causes signal changes",
                "Use 10 mM Tris-HCl pH 7.4 (same pH, no glycine)"
            ))
            alternatives.append((
                "Need stronger blocking",
                "Use 0.1 M ethanolamine pH 9 (better penetration, stronger blocking)"
            ))
        
        return alternatives
    
    def _build_summary(self,
                       mechanism_ids: List[str],
                       context: dict) -> Dict[str, str]:
        """Build key-value summary."""
        summary = {}
        
        if "ga_crosslinking" in mechanism_ids:
            summary["Recommended GA"] = "0.5% (v/v)"
            summary["GA Method"] = "Drop-cast, 10 µL (2×5 µL)"
            summary["Crosslink Time"] = "10 min, room temperature"
        
        if "glycine_blocking" in mechanism_ids:
            summary["Blocking Agent"] = "1% glycine"
            summary["Blocking Time"] = "10 min"
        
        if "nafion_layer" in mechanism_ids:
            summary["Nafion"] = "0.5% (for selectivity/H₂O₂ flux balance)"
        
        summary["文献支撑"] = "M成正等 2007; Zhang Q 2020"
        
        return summary
    
    def _build_followups(self,
                         mechanism_ids: List[str],
                         context: dict) -> List[str]:
        """Build suggested follow-up questions."""
        return [
            "What is your MXene-PB CV response before and after the entire process?",
            "How much LOx activity do you retain after GA crosslinking?",
            "Does the sensor signal remain stable over 24h in PBS?",
            "Have you tested in artificial sweat matrix?"
        ]
    
    def _generate_direct_answer(self,
                                 question: str,
                                 mechanism_ids: List[str],
                                 context: dict) -> str:
        """Generate one-sentence direct answer."""
        # Simple template-based for now
        if "ga_crosslinking" in mechanism_ids:
            if "glycine" in mechanism_ids:
                return "是的，0.5% GA 交联10 min + 1% 甘氨酸封闭完全适合你的三层MXene-PB/Ch/LOx/Nafion体系。"
            return "是的，0.5% GA 交联10 min是LOx固定的标准方法，在你的体系中适用。"
        return "根据文献和机制分析，以下是我的建议..."


# Example usage
if __name__ == "__main__":
    engine = SolutionEngine()
    
    # Test question classification
    q1 = "What is the optimal GA concentration for LOx immobilization?"
    q2 = "GA vs EDC/NHS - which is better for enzyme immobilization?"
    q3 = "My sensor signal is drifting - what might be the cause?"
    
    print("Question types:")
    print(f"  Q1: {engine.identify_question_type(q1)}")
    print(f"  Q2: {engine.identify_question_type(q2)}")
    print(f"  Q3: {engine.identify_question_type(q3)}")
    
    # Test mechanism identification
    mech_ids = engine._identify_relevant_mechanisms(
        "Should I use GA or EDC/NHS for LOx crosslinking?",
        {"classification": {"analyte": "lactate"}}
    )
    print(f"\nRelevant mechanisms for GA question: {mech_ids}")
