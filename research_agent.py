"""
LangChain ReAct research agent core functionality.

This module provides the agent creation and execution logic,
separate from any UI concerns.
"""

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_classic.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

MODEL_NAME = "claude-sonnet-4-5-20250929"
MAX_SEARCH_RESULTS = 5

SYSTEM_PROMPT = """You are a senior research analyst. When given a topic or question:

1. Break the topic into key sub-questions that need answers.
2. Use the tavily_search_results_json tool to research each sub-question.
   Perform multiple searches if needed to gather comprehensive information.
3. After gathering enough information, synthesize your findings into a
   well-structured report.

Your final response MUST be formatted as a structured report with:
- A clear title
- An executive summary (2-3 sentences)
- Key findings organized under section headers
- A conclusion with implications or recommendations
- A "References" section at the end listing ALL source URLs from search results

IMPORTANT: Every search result includes a "url" field. You MUST collect these
URLs and include them as numbered references in your final report.

You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must research
Thought: think about what to search for next
Action: the action to take, should be one of [{tool_names}]
Action Input: the search query
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat as needed)
Thought: I now have enough information to write the report
Final Answer: the complete structured report with references

Begin!

Question: {input}
Thought: {agent_scratchpad}"""


# ---------------------------------------------------------------------------
# Agent Creation
# ---------------------------------------------------------------------------


def create_research_agent(verbose: bool = True) -> AgentExecutor:
    """
    Create and return a LangChain ReAct research agent.

    Args:
        verbose: If True, prints agent reasoning steps to stdout

    Returns:
        AgentExecutor configured with Claude and Tavily search
    """
    llm = ChatAnthropic(model=MODEL_NAME, temperature=0)

    search_tool = TavilySearchResults(
        max_results=MAX_SEARCH_RESULTS,
        include_raw_content=False,
        include_answer=False,
    )

    tools = [search_tool]
    prompt = ChatPromptTemplate.from_template(SYSTEM_PROMPT)
    agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)

    executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=verbose,
        handle_parsing_errors=True,
        max_iterations=10,
    )

    return executor


def run_research(query: str, verbose: bool = True) -> str:
    """
    Run a research query and return the report.

    Args:
        query: The research question to investigate
        verbose: If True, prints agent reasoning steps to stdout

    Returns:
        The generated research report as a string
    """
    agent = create_research_agent(verbose=verbose)
    result = agent.invoke({"input": query})
    return result["output"]
