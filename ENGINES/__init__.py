"""
ENGINES Package
知识引擎包

Contains:
- expert.py: Domain profiles and literature knowledge base
- retriever.py: Literature search and retrieval
- solution.py: Solution synthesis and mechanism analysis
"""

from .expert import KnowledgeBase, DomainProfile, Paper, LiteratureSynthesis, load_domain_template, DOMAIN_TEMPLATES
from .retriever import LiteratureRetriever, SearchQuery, SearchResult, WebSearchInterface
from .solution import SolutionEngine, Solution, QuestionType, MechanismExplanation

__all__ = [
    'KnowledgeBase',
    'DomainProfile', 
    'Paper',
    'LiteratureSynthesis',
    'LiteratureRetriever',
    'SearchQuery',
    'SearchResult',
    'SolutionEngine',
    'Solution',
    'MechanismExplanation',
    'QuestionType',
    'load_domain_template',
    'DOMAIN_TEMPLATES'
]
