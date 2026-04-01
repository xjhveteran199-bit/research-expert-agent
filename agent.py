#!/usr/bin/env python3
"""
Research Expert Agent - Main Entry Point
文献百事通 - 主程序

Usage:
    python agent.py                           # Interactive mode
    python agent.py --query "your question"   # Single query mode
    python agent.py --domain lactate          # Domain setup mode
"""

import argparse
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from ENGINES.expert import KnowledgeBase, load_domain_template, DomainProfile
from ENGINES.retriever import LiteratureRetriever
from ENGINES.solution import SolutionEngine, QuestionType


class ResearchExpertAgent:
    """
    Main agent class integrating all components.
    
    Workflow:
    1. Load/create domain profile
    2. Load literature database
    3. For each query:
       a. Classify question type
       b. Retrieve relevant literature
       c. Synthesize solution
       d. Present answer with references
    """
    
    def __init__(self, 
                 literature_db_path: str = None,
                 domain_id: str = None):
        """
        Initialize the agent.
        
        Args:
            literature_db_path: Path to literature database markdown file
            domain_id: Pre-defined domain ID (e.g., 'wearable_lactate_electrochemical')
        """
        # Default paths
        if literature_db_path is None:
            literature_db_path = str(project_root / "KNOWLEDGE" / "literature_database.md")
        
        # Initialize components
        self.kb = KnowledgeBase(literature_db_path)
        self.kb.load_literature_db()
        
        self.retriever = LiteratureRetriever()
        self.solution_engine = SolutionEngine()
        
        # Load domain
        self.domain = None
        if domain_id:
            self.domain = load_domain_template(domain_id)
    
    def define_domain(self, domain_profile: dict) -> DomainProfile:
        """
        Define a new research domain.
        
        Args:
            domain_profile: dict with domain classification
            
        Returns:
            DomainProfile object
        """
        profile = DomainProfile(
            id=domain_profile.get("id", "custom_domain"),
            name=domain_profile.get("name", "Custom Domain"),
            analyte=domain_profile.get("analyte", ""),
            matrix=domain_profile.get("matrix", ""),
            substrate=domain_profile.get("substrate", ""),
            transduction=domain_profile.get("transduction", ""),
            recognition=domain_profile.get("recognition", ""),
            application=domain_profile.get("application", ""),
            fabrication=domain_profile.get("fabrication", ""),
            collection=domain_profile.get("collection", ""),
            subproblems=domain_profile.get("subproblems", []),
            gaps=domain_profile.get("research_gaps", [])
        )
        self.domain = profile
        return profile
    
    def query(self, 
              question: str,
              context: dict = None) -> str:
        """
        Process a user query and return a comprehensive answer.
        
        Args:
            question: User's question in Chinese or English
            context: Optional context about user's setup
            
        Returns:
            Markdown-formatted answer
        """
        if self.domain is None:
            return "❌ Please define a research domain first using agent.define_domain()"
        
        # Update context with defaults
        if context is None:
            context = {}
        context.setdefault("domain", self.domain.to_dict())
        
        # Step 1: Classify question type
        q_type = self.solution_engine.identify_question_type(question)
        print(f"[Debug] Question type: {q_type.value}")
        
        # Step 2: Build search queries
        queries = self.retriever.build_query(
            biomarker=self.domain.analyte,
            subproblem="",  # Would need to detect from question
            specific_topic=question[:50]
        )
        print(f"[Debug] Search queries: {queries[:2]}...")
        
        # Step 3: Search literature
        # In production, this would call actual web search
        # results = self.retriever.search(queries)
        results = []  # Placeholder
        
        # Step 4: Synthesize solution
        solution = self.solution_engine.synthesize(
            question=question,
            domain_profile=self.domain.to_dict(),
            context=context,
            literature_results=results
        )
        
        # Step 5: Return markdown answer
        return solution.to_markdown()
    
    def interactive_mode(self):
        """Run the agent in interactive mode."""
        print("=" * 60)
        print("🧠 Research Expert Agent - 文献百事通")
        print("=" * 60)
        print()
        
        if self.domain:
            print(f"Domain: {self.domain.name}")
            print(f"Analyte: {self.domain.analyte}")
            print(f"Matrix: {self.domain.matrix}")
            print()
        else:
            print("⚠️  No domain loaded.")
            print("Available domains:")
            print("  - wearable_lactate_electrochemical")
            print("  - wearable_glucose_electrochemical")
            print("  - wearable_cortisol_electrochemical")
            print()
        
        print("Type your question (or 'quit' to exit):")
        print()
        
        while True:
            try:
                question = input("❓ ").strip()
                
                if question.lower() in ['quit', 'exit', 'q']:
                    print("Goodbye!")
                    break
                
                if not question:
                    continue
                
                print("\n" + "=" * 60)
                answer = self.query(question)
                print(answer)
                print("=" * 60 + "\n")
                
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Research Expert Agent - 文献百事通"
    )
    parser.add_argument(
        "--query", "-q",
        type=str,
        help="Single query to answer"
    )
    parser.add_argument(
        "--domain", "-d",
        type=str,
        default="wearable_lactate_electrochemical",
        help="Domain ID to load"
    )
    parser.add_argument(
        "--literature-db",
        type=str,
        help="Path to literature database"
    )
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Run in interactive mode"
    )
    
    args = parser.parse_args()
    
    # Initialize agent
    agent = ResearchExpertAgent(
        literature_db_path=args.literature_db,
        domain_id=args.domain
    )
    
    if args.query:
        # Single query mode
        answer = agent.query(args.query)
        print(answer)
    elif args.interactive:
        # Interactive mode
        agent.interactive_mode()
    else:
        # Default: show help
        parser.print_help()


if __name__ == "__main__":
    main()
