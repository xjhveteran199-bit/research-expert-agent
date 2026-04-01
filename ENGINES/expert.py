"""
Research Expert Agent - Literature and Knowledge Management Engine
文献百事通 - 文献与知识管理引擎

This module manages domain profiles, literature databases,
and knowledge synthesis for the expert system.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional
from pathlib import Path
import json
import re


@dataclass
class Paper:
    """Represents a scientific paper."""
    title: str
    authors: str
    year: int
    journal: str
    doi: str
    if_factor: Optional[float] = None
    biomarker: str = ""
    key_finding: str = ""
    mechanism: str = ""
    relevance: str = ""
    
    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "authors": self.authors,
            "year": self.year,
            "journal": self.journal,
            "doi": self.doi,
            "if": self.if_factor,
            "biomarker": self.biomarker,
            "key_finding": self.key_finding,
            "mechanism": self.mechanism,
            "relevance": self.relevance
        }


@dataclass
class DomainProfile:
    """Represents a research domain profile."""
    id: str
    name: str
    analyte: str
    matrix: str
    substrate: str
    transduction: str
    recognition: str
    application: str
    fabrication: str = ""
    collection: str = ""
    subproblems: List[str] = field(default_factory=list)
    gaps: List[str] = field(default_factory=list)
    landmark_papers: List[str] = field(default_factory=list)
    sota_metrics: Dict[str, str] = field(default_factory=dict)
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "classification": {
                "analyte": self.analyte,
                "matrix": self.matrix,
                "substrate": self.substrate,
                "transduction": self.transduction,
                "recognition": self.recognition,
                "application": self.application,
                "fabrication": self.fabrication,
                "collection": self.collection
            },
            "subproblems": self.subproblems,
            "research_gaps": self.gaps,
            "landmark_papers": self.landmark_papers,
            "state_of_the_art": self.sota_metrics
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'DomainProfile':
        c = data.get("classification", {})
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            analyte=c.get("analyte", ""),
            matrix=c.get("matrix", ""),
            substrate=c.get("substrate", ""),
            transduction=c.get("transduction", ""),
            recognition=c.get("recognition", ""),
            application=c.get("application", ""),
            fabrication=c.get("fabrication", ""),
            collection=c.get("collection", ""),
            subproblems=data.get("subproblems", []),
            gaps=data.get("research_gaps", []),
            landmark_papers=data.get("landmark_papers", []),
            sota_metrics=data.get("state_of_the_art", {})
        )


@dataclass
class LiteratureSynthesis:
    """Synthesis of literature for a specific subproblem."""
    subproblem: str
    consensus: List[str] = field(default_factory=list)
    controversies: List[str] = field(default_factory=list)
    emerging_trends: List[str] = field(default_factory=list)
    gaps: List[str] = field(default_factory=list)
    key_papers: List[Paper] = field(default_factory=list)


class KnowledgeBase:
    """Main knowledge management class."""
    
    def __init__(self, db_path: str):
        self.db_path = Path(db_path)
        self.domains: Dict[str, DomainProfile] = {}
        self.literature_db: List[Paper] = []
        self.synthesis_cache: Dict[str, LiteratureSynthesis] = {}
        
    def load_literature_db(self) -> None:
        """Load literature database from markdown file."""
        if not self.db_path.exists():
            print(f"[Warning] Literature database not found at {self.db_path}")
            return
            
        with open(self.db_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Parse papers from markdown
        papers = self._parse_literature_md(content)
        self.literature_db = papers
        print(f"[Info] Loaded {len(self.literature_db)} papers from database")
    
    def _parse_literature_md(self, content: str) -> List[Paper]:
        """Parse literature database markdown file."""
        papers = []
        # Simple parsing - look for table rows or bullet points with DOIs
        lines = content.split('\n')
        
        for line in lines:
            # Look for DOI patterns
            doi_match = re.search(r'10\.\d{4,}/[^\s]+', line)
            if doi_match:
                doi = doi_match.group(0)
                # Extract basic info
                year_match = re.search(r'\((\d{4})\)', line)
                if year_match:
                    year = int(year_match.group(1))
                else:
                    year = 2024
                    
                # Try to extract journal/IF
                if_match = re.search(r'IF[~]*:?\s*(\d+\.?\d*)', line)
                if_factor = float(if_match.group(1)) if if_match else None
                
                papers.append(Paper(
                    title="",
                    authors="",
                    year=year,
                    journal="",
                    doi=doi,
                    if_factor=if_factor
                ))
        
        return papers
    
    def search_papers(self, 
                     biomarker: Optional[str] = None,
                     min_if: float = 0,
                     year_range: tuple = (2021, 2026),
                     keyword: str = "") -> List[Paper]:
        """Search papers by criteria."""
        results = []
        
        for paper in self.literature_db:
            # Filter by year
            if not (year_range[0] <= paper.year <= year_range[1]):
                continue
                
            # Filter by IF
            if paper.if_factor and paper.if_factor < min_if:
                continue
                
            # Filter by biomarker
            if biomarker:
                if biomarker.lower() not in paper.biomarker.lower():
                    continue
                    
            # Filter by keyword
            if keyword:
                kw_lower = keyword.lower()
                in_title = kw_lower in paper.title.lower() if paper.title else False
                in_journal = kw_lower in paper.journal.lower() if paper.journal else False
                if not (in_title or in_journal):
                    continue
                    
            results.append(paper)
            
        return results
    
    def add_paper(self, paper: Paper) -> None:
        """Add a new paper to the database."""
        # Check for duplicates by DOI
        existing_dois = {p.doi for p in self.literature_db if p.doi}
        if paper.doi and paper.doi in existing_dois:
            print(f"[Info] Paper with DOI {paper.doi} already exists")
            return
            
        self.literature_db.append(paper)
        print(f"[Info] Added paper: {paper.title[:50]}...")
    
    def save_literature_db(self, output_path: Optional[str] = None) -> None:
        """Save updated literature database to markdown."""
        path = Path(output_path) if output_path else self.db_path
        
        lines = [
            "# Literature Database\n",
            f"Total papers: {len(self.literature_db)}\n",
            "---\n"
        ]
        
        for paper in self.literature_db:
            lines.append(f"## {paper.title}\n")
            lines.append(f"- **Authors:** {paper.authors}\n")
            lines.append(f"- **Year:** {paper.year}\n")
            lines.append(f"- **Journal:** {paper.journal}\n")
            if paper.if_factor:
                lines.append(f"- **IF:** {paper.if_factor}\n")
            lines.append(f"- **DOI:** {paper.doi}\n")
            if paper.key_finding:
                lines.append(f"- **Key Finding:** {paper.key_finding}\n")
            lines.append("\n")
        
        with open(path, 'w', encoding='utf-8') as f:
            f.writelines(lines)
            
        print(f"[Info] Saved {len(self.literature_db)} papers to {path}")


# Pre-defined domain templates
DOMAIN_TEMPLATES = {
    "wearable_lactate_electrochemical": DomainProfile(
        id="wearable_lactate_electrochemical",
        name="Wearable Electrochemical Lactate Sensor",
        analyte="Lactate",
        matrix="Sweat",
        substrate="Flexible polymer/Textile",
        transduction="Amperometric",
        recognition="Lactate Oxidase (LOx)",
        application="Sports Performance Monitoring",
        subproblems=[
            "Enzyme immobilization (GA, EDC/NHS, physical entrapment)",
            "Anti-interference (AA, UA, acetaminophen)",
            "Signal transduction (mediator vs. direct electron transfer)",
            "Sample acquisition (microfluidic integration)",
            "Long-term stability (enzyme degradation, delamination)",
            "Calibration (in-situ, drift compensation)"
        ],
        gaps=[
            "Real-time blood-sweat lactate correlation",
            "Long-term stability > 24h in real sweat",
            "Low-concentration detection in passive sweating"
        ],
        sota_metrics={
            "LOD": "0.1-5 mM",
            "Linear range": "0.5-20 mM",
            "Stability": "4-24h (in vitro)",
            "Response time (t90)": "< 10 s"
        }
    ),
    
    "wearable_glucose_electrochemical": DomainProfile(
        id="wearable_glucose_electrochemical",
        name="Wearable Electrochemical Glucose Sensor",
        analyte="Glucose",
        matrix="Sweat/Interstitial Fluid",
        substrate="Flexible polymer/Textile",
        transduction="Amperometric",
        recognition="Glucose Oxidase (GOx)",
        application="Diabetes Management",
        subproblems=[
            "Enzyme immobilization stability",
            "Anti-interference (AA, UA, electroactive species)",
            "Mediator vs. direct electron transfer",
            "Miniaturization and integration",
            "Long-term calibration and drift"
        ],
        gaps=[
            "Non-invasive correlation with blood glucose",
            "Long-term stability > 7 days",
            "Real-time continuous monitoring accuracy"
        ],
        sota_metrics={
            "LOD": "0.01-0.5 mM",
            "Linear range": "0.1-30 mM",
            "Stability": "24h-7 days",
            "Response time": "< 5 s"
        }
    ),
    
    "wearable_cortisol_electrochemical": DomainProfile(
        id="wearable_cortisol_electrochemical",
        name="Wearable Electrochemical Cortisol Sensor",
        analyte="Cortisol",
        matrix="Sweat",
        substrate="Flexible polymer",
        transduction="Impedimetric/Amperometric",
        recognition="Antibody/Aptamer/MIP",
        application="Stress Monitoring",
        subproblems=[
            "Recognition element immobilization",
            "Iontophoresis for sweat extraction",
            "Anti-interference",
            "Signal amplification",
            "Long-term stability of biorecognition"
        ],
        gaps=[
            "Continuous cortisol monitoring",
            "Cortisol-sweat kinetics",
            "Individual baseline variation"
        ],
        sota_metrics={
            "LOD": "0.1-10 ng/mL",
            "Linear range": "1-100 ng/mL",
            "Stability": "1-7 days",
            "Response time": "5-30 min"
        }
    )
}


def load_domain_template(domain_id: str) -> Optional[DomainProfile]:
    """Load a pre-defined domain template."""
    return DOMAIN_TEMPLATES.get(domain_id)


# Example usage
if __name__ == "__main__":
    kb = KnowledgeBase("KNOWLEDGE/literature_database.md")
    kb.load_literature_db()
    
    # Search for lactate papers
    lactate_papers = kb.search_papers(biomarker="lactate", min_if=10)
    print(f"\nFound {len(lactate_papers)} lactate papers with IF > 10")
    
    # Search for general wearable sensor reviews
    review_papers = kb.search_papers(keyword="review", min_if=10)
    print(f"Found {len(review_papers)} review papers with IF > 10")
