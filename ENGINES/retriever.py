"""
Literature Retrieval Engine
文献检索引擎

Real-time literature search with web integration
and literature database querying.
"""

from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
import re
import json

# Note: In production, this would use actual web search APIs
# For this implementation, we provide the search template structure


@dataclass
class SearchQuery:
    """Structured search query."""
    base_query: str
    filters: List[str]
    year_range: Tuple[int, int]
    min_if: float
    source: str = "all"  # "web", "db", "all"


@dataclass
class SearchResult:
    """Individual search result."""
    title: str
    authors: str
    year: int
    journal: str
    doi: str
    if_factor: Optional[float]
    url: str
    snippet: str
    relevance_score: float


class LiteratureRetriever:
    """Main retrieval engine."""
    
    # Query templates for common biosensor searches
    QUERY_TEMPLATES = {
        "enzyme_immobilization": [
            "{enzyme} {crosslinker} immobilization electrochemical sensor 2021 2022 2023 2024",
            "{enzyme} glutaraldehyde crosslinking optimization",
            "enzyme immobilization stability wearable biosensor"
        ],
        "anti_interference": [
            "anti-interference layer electrochemical biosensor wearable sweat",
            "Nafion layer selectivity ascorbic acid uric acid",
            "layer-by-layer assembly electrochemical biosensor anti-interference"
        ],
        "transduction": [
            "electron transfer mechanism enzyme electrode mediator",
            "direct electron transfer {enzyme} electrode",
            "redox mediator electrochemical biosensor sensitivity"
        ],
        "microfluidic": [
            "microfluidic wearable sweat sensor integration 2021 2022 2023 2024",
            "passive sweat extraction microfluidic biosensor",
            "iontophoresis sweat extraction wearable biosensor"
        ],
        "stability": [
            "long-term stability wearable electrochemical biosensor enzyme",
            "enzyme degradation sensor drift compensation",
            "biofouling prevention electrochemical sensor wearable"
        ],
        "mxene": [
            "MXene electrochemical biosensor enzyme immobilization 2021 2022 2023 2024",
            "MXene biosensor wearable flexible electrode",
            "MXene prussian blue biosensor glucose lactate"
        ]
    }
    
    # Biomarker-specific search queries
    BIOMARKER_QUERIES = {
        "lactate": [
            "lactate oxidase electrochemical sensor wearable sweat 2021 2022 2023 2024",
            "lactate biosensor MXene graphene flexible electrode",
            "lactate amperometric sensor sports monitoring",
            "sweat lactate real-time monitoring electrochemical"
        ],
        "glucose": [
            "wearable glucose electrochemical sensor sweat interstitial fluid 2021 2022 2023 2024",
            "non-invasive glucose biosensor electrochemical",
            "glucose oxidase immobilization flexible electrode wearable"
        ],
        "cortisol": [
            "wearable electrochemical cortisol biosensor 2021 2022 2023 2024",
            "cortisol aptamer antibody electrochemical sensor stress",
            "molecularly imprinted polymer cortisol wearable sensor"
        ],
        "uric_acid": [
            "uric acid electrochemical sensor wearable sweat 2021 2022 2023 2024",
            "uric acid biosensor graphene modified electrode"
        ],
        "ph": [
            "wearable pH sensor electrochemical sweat flexible 2021 2022 2023 2024",
            "solid contact pH electrode wearable biosensor"
        ],
        "sodium": [
            "sodium ion wearable sensor electrochemical sweat 2021 2022 2023 2024",
            "Na+ ion selective electrode potentiometric wearable"
        ],
        "general": [
            "wearable electrochemical biosensor review 2021 2022 2023 2024",
            "flexible electrochemical sensor biosensor advanced materials",
            "sweat biosensor microfluidic integration review"
        ]
    }
    
    def __init__(self, web_search_func=None, db_query_func=None):
        """
        Initialize retriever.
        
        Args:
            web_search_func: Function for web search (default: None, use built-in)
            db_query_func: Function to query local literature database
        """
        self.web_search_func = web_search_func
        self.db_query_func = db_query_func
    
    def build_query(self, 
                   biomarker: str = "",
                   subproblem: str = "",
                   specific_topic: str = "") -> List[str]:
        """Build search queries based on context."""
        queries = []
        
        # Start with biomarker-specific queries
        if biomarker.lower() in self.BIOMARKER_QUERIES:
            queries.extend(self.BIOMARKER_QUERIES[biomarker.lower()])
        
        # Add subproblem-specific queries
        if subproblem in self.QUERY_TEMPLATES:
            for template in self.QUERY_TEMPLATES[subproblem]:
                queries.append(template.format(
                    enzyme=biomarker if biomarker else "enzyme",
                    crosslinker="glutaraldehyde"
                ))
        
        # Add specific topic
        if specific_topic:
            queries.insert(0, f"{specific_topic} {biomarker} 2021 2022 2023 2024".strip())
        
        # Remove duplicates while preserving order
        seen = set()
        unique_queries = []
        for q in queries:
            q_norm = q.lower().strip()
            if q_norm not in seen:
                seen.add(q_norm)
                unique_queries.append(q)
        
        return unique_queries[:5]  # Limit to top 5 queries
    
    def search(self, 
              queries: List[str],
              max_results: int = 10) -> List[SearchResult]:
        """
        Execute search across queries.
        
        Returns list of SearchResult sorted by relevance.
        """
        all_results = []
        
        for query in queries:
            results = self._execute_single_search(query, max_results // len(queries))
            all_results.extend(results)
        
        # Deduplicate and sort
        seen_dois = set()
        unique_results = []
        for r in all_results:
            if r.doi and r.doi in seen_dois:
                continue
            if r.doi:
                seen_dois.add(r.doi)
            unique_results.append(r)
        
        # Sort by relevance
        unique_results.sort(key=lambda x: x.relevance_score, reverse=True)
        
        return unique_results[:max_results]
    
    def _execute_single_search(self, query: str, max_results: int) -> List[SearchResult]:
        """
        Execute a single search query.
        
        In production, this would call:
        - Web search (DuckDuckGo, Google Scholar, PubMed)
        - Or local literature database
        
        For now, returns structured search template.
        """
        # This would be replaced with actual web search in production
        return [
            SearchResult(
                title=f"Search result for: {query[:50]}...",
                authors="",
                year=2024,
                journal="",
                doi="",
                if_factor=None,
                url="",
                snippet="Web search would return results here",
                relevance_score=0.5
            )
        ]
    
    def search_by_mechanism(self, mechanism: str) -> List[SearchResult]:
        """Search papers specifically related to a mechanism."""
        mechanism_queries = [
            f"{mechanism} mechanism electrochemical biosensor",
            f"{mechanism} reaction kinetics enzyme electrode",
            f"surface chemistry {mechanism} biosensor"
        ]
        return self.search(mechanism_queries)
    
    def search_comparative(self, 
                          approach_a: str,
                          approach_b: str,
                          context: str = "") -> Dict[str, List[SearchResult]]:
        """Search for comparative studies between two approaches."""
        queries = [
            f"{approach_a} vs {approach_b} electrochemical biosensor comparison",
            f"{approach_a} {approach_b} enzyme immobilization efficiency",
            f"{context} {approach_a} {approach_b}" if context else ""
        ]
        results = self.search([q for q in queries if q])
        
        return {
            "approach_a": [r for r in results if approach_a.lower() in r.title.lower()],
            "approach_b": [r for r in results if approach_b.lower() in r.title.lower()],
            "comparative": results[:3]  # Best comparative results first
        }


class WebSearchInterface:
    """
    Interface for web search.
    
    In production with OpenClaw, this would use the built-in web_search tool.
    """
    
    @staticmethod
    def search(query: str, count: int = 10) -> Dict:
        """
        Perform web search.
        
        Returns dict with:
        - results: list of {title, url, snippet}
        - count: number of results
        """
        # Placeholder - in OpenClaw, use:
        # from tools import web_search
        # result = web_search(query=query, count=count)
        return {
            "query": query,
            "count": count,
            "results": []
        }


def parse_search_results(raw_results: Dict) -> List[SearchResult]:
    """Parse raw search results into SearchResult objects."""
    results = []
    
    for item in raw_results.get("results", []):
        # Extract DOI if present
        doi = ""
        doi_match = re.search(r'10\.\d{4,}/[^\s]+', item.get("url", ""))
        if doi_match:
            doi = doi_match.group(0)
        
        # Extract IF from snippet if available
        if_match = re.search(r'IF[:\s]*(\d+\.?\d*)', item.get("snippet", ""))
        if_factor = float(if_match.group(1)) if if_match else None
        
        results.append(SearchResult(
            title=item.get("title", ""),
            authors="",  # Would need additional parsing
            year=2024,   # Would need additional parsing
            journal="",
            doi=doi,
            if_factor=if_factor,
            url=item.get("url", ""),
            snippet=item.get("snippet", ""),
            relevance_score=0.5
        ))
    
    return results


# Example usage
if __name__ == "__main__":
    retriever = LiteratureRetriever()
    
    # Build queries for lactate sensor GA crosslinking
    queries = retriever.build_query(
        biomarker="lactate",
        subproblem="enzyme_immobilization",
        specific_topic="glutaraldehyde glycine blocking"
    )
    
    print("Search queries:")
    for q in queries:
        print(f"  - {q}")
