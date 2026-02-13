"""
Streamlit UI for LangChain ReAct Research Agent.

Usage:
    streamlit run main.py
"""

import streamlit as st
from datetime import datetime
from research_agent import create_research_agent

# ---------------------------------------------------------------------------
# Streamlit UI
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="Research Agent",
    page_icon="🔍",
    layout="wide",
)

st.title("🔍 AI Research Agent")
st.markdown(
    "Enter a research question and the agent will search the web, "
    "analyze findings, and generate a structured report with references."
)

# Sidebar
with st.sidebar:
    st.header("About")
    st.markdown(
        """
        This research agent uses:
        - **LLM**: Anthropic Claude Sonnet 4.5
        - **Search**: Tavily API
        - **Agent**: LangChain ReAct pattern

        The agent autonomously:
        1. Decomposes your question
        2. Searches the web iteratively
        3. Synthesizes a structured report
        """
    )
    st.divider()
    st.markdown("Built with LangChain & Streamlit")

# Main input
query = st.text_area(
    "Research Question",
    placeholder="Example: Compare running shoes from Nike and Brooks with specifications and top 3 features",
    height=100,
)

col1, col2 = st.columns([1, 5])
with col1:
    search_button = st.button("🔎 Research", type="primary", use_container_width=True)

# Run agent on button click
if search_button:
    if not query.strip():
        st.error("Please enter a research question.")
    else:
        with st.spinner("🤖 Agent is researching... (this may take 30-60 seconds)"):
            try:
                agent = create_research_agent(verbose=True)
                result = agent.invoke({"input": query})
                report = result["output"]

                # Store in session state
                st.session_state["report"] = report
                st.session_state["query"] = query
                st.session_state["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            except Exception as e:
                st.error(f"Error during research: {str(e)}")
                st.stop()

# Display report if available
if "report" in st.session_state:
    st.success("✅ Research complete!")

    # Display report
    st.markdown("---")
    st.markdown(st.session_state["report"])

    # Download button
    st.markdown("---")
    filename = f"research_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"

    # Create markdown content with metadata
    download_content = f"""# Research Report

**Query:** {st.session_state['query']}
**Generated:** {st.session_state['timestamp']}
**Agent:** LangChain ReAct with Claude Sonnet 4.5

---

{st.session_state['report']}
"""

    st.download_button(
        label="📥 Download Report (Markdown)",
        data=download_content,
        file_name=filename,
        mime="text/markdown",
        use_container_width=False,
    )
