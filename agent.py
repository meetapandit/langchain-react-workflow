"""
CLI for LangChain ReAct Research Agent.

Usage:
    python agent.py "Your research question here"
    python agent.py  # interactive prompt
"""

import sys
from research_agent import run_research


def get_query() -> str:
    """Get the research query from CLI args or interactive input."""
    if len(sys.argv) > 1:
        return " ".join(sys.argv[1:])
    return input("\nEnter your research query: ").strip()


def main():
    query = get_query()
    if not query:
        print("Error: No query provided.")
        sys.exit(1)

    print(f"\n{'=' * 60}")
    print(f"Research Query: {query}")
    print(f"{'=' * 60}\n")

    report = run_research(query, verbose=True)

    print(f"\n{'=' * 60}")
    print("RESEARCH REPORT")
    print(f"{'=' * 60}\n")
    print(report)


if __name__ == "__main__":
    main()
