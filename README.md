# LangChain ReAct Research Agent

A ReAct (Reasoning + Acting) agent built with LangChain, Anthropic Claude, and Tavily Search. Give it any research question and it will autonomously search the web, reason about the results, and produce a structured report with citations.

## Features

- **Autonomous Research** — The agent decomposes complex questions, performs multiple web searches, and synthesizes findings
- **Structured Reports** — Generates well-organized reports with executive summaries, key findings, conclusions, and source references
- **Two Interfaces** — Use the web UI (Streamlit) or command-line interface
- **Markdown Export** — Download reports as `.md` files with metadata
- **Modular Design** — Separate concerns for easy customization and testing

## Quick Start

### 1. Install Dependencies

This project uses [uv](https://docs.astral.sh/uv/) for fast dependency management:

```bash
uv sync
```

### 2. Configure API Keys

Create a `.env` file with your API keys:

```bash
cp .env.example .env
```

Edit `.env` and add:
- `ANTHROPIC_API_KEY` from [Anthropic Console](https://console.anthropic.com/)
- `TAVILY_API_KEY` from [Tavily](https://tavily.com/)

### 3. Run the Application

**Web UI (Streamlit):**
```bash
uv run streamlit run main.py
```
Open your browser to `http://localhost:8501`, enter a research question, and click "Research". Download the report as Markdown when complete.

**Command-Line:**
```bash
uv run agent.py "What are the latest developments in quantum computing?"
```

Or run without arguments for an interactive prompt:
```bash
uv run agent.py
```

## Example Usage

**Question:**
> Compare running shoes from Nike and Brooks with product specifications and top 3 features

**The agent will:**
1. Break down the question into sub-topics (Nike specs, Brooks specs, feature comparison)
2. Search the web multiple times to gather information
3. Analyze and synthesize the findings
4. Generate a structured report with:
   - Executive summary
   - Product specifications for each brand
   - Top 3 features comparison
   - Conclusion with recommendations
   - References (URLs from all searches)

## How It Works

The agent uses the **ReAct pattern** (Reason + Act):

1. **Reason** — Analyzes the query and decides what information to search for
2. **Act** — Calls the Tavily search tool with targeted queries
3. **Observe** — Reads search results and decides if more research is needed
4. **Repeat** — Continues searching until it has comprehensive information
5. **Synthesize** — Produces a structured report with all findings and sources

### Technology Stack

- **[LangChain](https://python.langchain.com/)** — Agent orchestration framework
- **[Anthropic Claude](https://www.anthropic.com/claude)** (Sonnet 4.5) — Reasoning and report generation
- **[Tavily Search](https://tavily.com/)** — Real-time web search API
- **[Streamlit](https://streamlit.io/)** — Web UI framework
- **Python 3.12** — Runtime environment
- **[uv](https://docs.astral.sh/uv/)** — Package manager

## Project Structure

```
langchain-react-workflow/
├── research_agent.py    # Core LangChain agent logic
├── main.py              # Streamlit web UI
├── agent.py             # Command-line interface
├── .env.example         # API key template
├── pyproject.toml       # Dependencies and project metadata
└── README.md            # This file
```

## Configuration

Edit `research_agent.py` to customize:

- **Model:** Change `MODEL_NAME` to use different Claude models
- **Search depth:** Adjust `MAX_SEARCH_RESULTS` (default: 5 results per search)
- **System prompt:** Modify `SYSTEM_PROMPT` to change report format or agent behavior
- **Max iterations:** Change `max_iterations` in `create_research_agent()` (default: 10)

## Development

### Adding Dependencies

```bash
uv add <package-name>
```

### Running in GitHub Codespaces

This project is configured for [GitHub Codespaces](https://github.com/features/codespaces) with a devcontainer. The environment includes:
- Python 3.12
- Node.js (for Claude Code CLI)
- uv package manager (auto-installed)

Simply open in Codespaces and run `uv sync` to get started.

### Modular Architecture

The codebase separates concerns for maintainability:

- **`research_agent.py`** contains all LangChain logic (agent creation, prompts, tools)
- **`main.py`** contains only Streamlit UI code
- **`agent.py`** contains only CLI code

Both UIs import and use the shared `research_agent` module, ensuring consistency.

## API Costs

- **Anthropic Claude:** Pay-per-token pricing. A typical research query (3-5 searches, detailed report) costs ~$0.05-0.15
- **Tavily Search:** Free tier includes 1,000 searches/month. Each research query uses 3-10 searches depending on complexity

## License

MIT License - feel free to use and modify for your projects.

## Future Enhancements

Ideas for improvements:

- Add more search tools (Google, Bing, academic databases)
- Support PDF export
- Add conversation history for follow-up questions
- Implement streaming output for real-time progress updates
- Add unit tests for the agent logic

## Acknowledgments

Built with:
- [LangChain](https://github.com/langchain-ai/langchain) agent framework
- [Anthropic Claude](https://www.anthropic.com/claude) for reasoning
- [Tavily](https://tavily.com/) for web search
- [Streamlit](https://streamlit.io/) for the UI
