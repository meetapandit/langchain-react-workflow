# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

langchain-react-workflow — A LangChain ReAct agent that uses Anthropic Claude and Tavily Search to research any topic and produce a structured report with source references.

## Development Environment

- Uses GitHub Codespaces with a devcontainer (`.devcontainer/devcontainer.json`)
- Python 3.12 (system Python in Codespace)
- Node.js installed via devcontainer features (for Claude Code CLI)

## Setup

```bash
uv sync
cp .env.example .env
# Edit .env with your ANTHROPIC_API_KEY and TAVILY_API_KEY
```

## Running

**Web UI (Streamlit):**
```bash
uv run streamlit run main.py
```
Then open the URL shown in the terminal (usually http://localhost:8501). Enter your research question, click "Research", and download the report as Markdown.

**CLI:**
```bash
uv run agent.py "Your research question here"
uv run agent.py  # interactive prompt
```

## Adding Dependencies

```bash
uv add <package-name>
```

## Architecture

Modular design with separate concerns:
- **`research_agent.py`** — Core LangChain agent logic (agent creation, configuration, execution)
- **`main.py`** — Streamlit web UI with markdown download
- **`agent.py`** — CLI for terminal usage

Both entry points import and use the shared `research_agent` module.

Agent implementation using LangChain's `AgentExecutor` with `create_react_agent`:
- **LLM**: Anthropic Claude Sonnet via `langchain-anthropic` (`ChatAnthropic`)
- **Search**: Tavily via `langchain-community` (`TavilySearchResults`) — returns URLs included as references in reports
- **Agent pattern**: ReAct (Reason + Act) — the agent decomposes questions, searches iteratively, and synthesizes a structured report
- **Prompt**: ReAct-formatted `ChatPromptTemplate` with `{tools}`, `{tool_names}`, `{input}`, `{agent_scratchpad}` placeholders

## Environment Variables

- `ANTHROPIC_API_KEY` — Required. From https://console.anthropic.com/
- `TAVILY_API_KEY` — Required. From https://tavily.com/
