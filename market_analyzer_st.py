from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
from openai import OpenAI
import streamlit as st

# Load API key
load_dotenv(override=True)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load LLM
llm = ChatOpenAI(model="gpt-4.1-mini")

# ================= STREAMLIT PAGE CONFIG =====================
st.set_page_config(
    page_title="MarketMind AI | Multi-Agent Research",
    page_icon="📊",
    layout="wide"
)

# ================= PROFESSIONAL INJECTABLE CSS ================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

:root {
    --ink: #17243b;
    --muted: #64748b;
    --accent: #3157c8;
    --accent-dark: #2446a8;
    --teal: #0f8b8d;
    --line: #e2e8f0;
    --surface: #ffffff;
    --page: #f4f7fb;
}

.stApp {
    background: var(--page);
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
}

section[data-testid="stMain"] {
    background:
        radial-gradient(circle at 85% 3%, rgba(49, 87, 200, 0.08), transparent 26%),
        radial-gradient(circle at 5% 35%, rgba(15, 139, 141, 0.06), transparent 22%),
        var(--page);
}

.block-container {
    max-width: 1380px;
    padding-top: 2.1rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    color: var(--ink) !important;
    font-family: 'Manrope', sans-serif !important;
    letter-spacing: -0.5px;
}

h1 { font-weight: 800 !important; }
h2, h3 { font-weight: 700 !important; }
p, label, li { color: #334155; }

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #eef3ff 0%, #f8faff 100%);
    border-right: 1px solid #e1e8f5;
}

section[data-testid="stSidebar"] > div {
    padding: 1.7rem 1.15rem;
}

section[data-testid="stSidebar"] h1 {
    color: #2446a8 !important;
    font-size: 1.45rem !important;
}

section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #71809a;
    font-size: 0.78rem;
}

/* Form and input surfaces */
div[data-testid="stForm"] {
    background: rgba(255,255,255,0.94);
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 1.25rem 1.35rem 1rem;
    box-shadow: 0 8px 28px rgba(23,36,59,0.045);
}

.stTextInput input, .stTextArea textarea {
    background: #fff;
    border: 1px solid #d9e2ef;
    border-radius: 10px;
    color: var(--ink);
}

.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: var(--accent);
    box-shadow: 0 0 0 2px rgba(49,87,200,0.12);
}

/* Buttons */
.stButton > button, .stFormSubmitButton > button {
    background: linear-gradient(135deg, #3157c8, #4774dc);
    color: #fff !important;
    border: 0;
    border-radius: 10px;
    min-height: 2.7rem;
    padding: 0.55rem 1.15rem;
    font-weight: 700;
    box-shadow: 0 5px 14px rgba(49,87,200,0.17);
    transition: all 0.2s ease;
}

.stButton > button:hover, .stFormSubmitButton > button:hover {
    background: linear-gradient(135deg, #2446a8, #315fc7);
    transform: translateY(-1px);
    box-shadow: 0 8px 18px rgba(49,87,200,0.22);
}

/* Summary metrics */
div[data-testid="stMetric"] {
    background: #fff;
    border: 1px solid var(--line);
    border-radius: 15px;
    padding: 17px 19px;
    box-shadow: 0 5px 18px rgba(23,36,59,0.045);
}

div[data-testid="stMetricLabel"] p {
    color: var(--muted) !important;
    font-weight: 600;
    font-size: 0.82rem;
}

div[data-testid="stMetricValue"] {
    color: var(--accent) !important;
    font-family: 'Manrope', sans-serif;
    font-weight: 800;
}

/* Tabs */
div[data-testid="stTabs"] button {
    color: #64748b;
    font-weight: 650;
}

div[data-testid="stTabs"] button[aria-selected="true"] {
    color: var(--accent) !important;
}

/* Expanders */
div[data-testid="stExpander"] {
    background: #fff;
    border: 1px solid var(--line);
    border-radius: 13px;
    overflow: hidden;
}

div[data-testid="stExpander"] summary {
    font-weight: 650;
    color: var(--ink);
}

/* Download button */
.stDownloadButton > button {
    background: #fff;
    color: var(--accent) !important;
    border: 1px solid #cbd7f3;
    border-radius: 10px;
    font-weight: 700;
}

.stDownloadButton > button:hover {
    background: #edf3ff;
    border-color: var(--accent);
}

/* Alerts and spinner */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

div[data-testid="stStatusWidget"] {
    border-radius: 12px;
}

hr { border-color: var(--line); }

/* Hero panel */
.market-hero {
    background: linear-gradient(120deg, #172b52 0%, #2446a8 66%, #168b91 120%);
    border-radius: 20px;
    padding: 1.65rem 1.8rem;
    margin: 0.2rem 0 1.3rem;
    color: white;
    box-shadow: 0 12px 30px rgba(31,62,133,0.16);
}

.market-hero h1 {
    color: #fff !important;
    font-size: 1.9rem !important;
    margin: 0 0 0.4rem 0;
}

.market-hero p {
    color: rgba(255,255,255,0.84) !important;
    margin: 0;
    font-size: 0.98rem;
}

.section-kicker {
    color: var(--teal);
    font-size: 0.74rem;
    font-weight: 800;
    letter-spacing: 1.1px;
    text-transform: uppercase;
    margin-bottom: 0.3rem;
}

@media (max-width: 768px) {
    .block-container { padding: 1.1rem; }
    .market-hero { padding: 1.2rem; }
    .market-hero h1 { font-size: 1.5rem !important; }
}
</style>
""", unsafe_allow_html=True)

# ================= SESSION STATE FOR UI ======================
if "market_result" not in st.session_state:
    st.session_state.market_result = None

if "market_topic" not in st.session_state:
    st.session_state.market_topic = ""

if "active_topic" not in st.session_state:
    st.session_state.active_topic = ""

if "coordinator_task" not in st.session_state:
    st.session_state.coordinator_task = ""

if "trends_output" not in st.session_state:
    st.session_state.trends_output = ""

if "competitors_output" not in st.session_state:
    st.session_state.competitors_output = ""

if "customers_output" not in st.session_state:
    st.session_state.customers_output = ""

if "final_report" not in st.session_state:
    st.session_state.final_report = ""

# State
class MarketState(TypedDict):
    topic: str
    task: str    #agent1 output
    trends: str  #agent2 output
    competitors: str   #agent3 output
    customers: str #agent4 output
    final_report: str #agent5 output


# Agent 1: Market Research Coordinator Agent
def Coordinator(state: MarketState):

    prompt = f"""
    You are a Market Research Coordinator Agent.

    Understand the user's market analysis topic:
    {state["topic"]}

    Prepare a clear research instruction for three agents:

    1. Market Trends Analysis Agent
    2. Competitor Analysis Agent
    3. Customer Analysis Agent

    Each agent should focus on a different aspect
    of the given market.

    Provide a common research objective.
    """

    response = llm.invoke(prompt)

    return {
        "task": response.content
    }


# Agent 2: Market Trends Analysis Agent
def Trends(state: MarketState):

    prompt = f"""
    You are a Market Trends Analysis Agent.

    Market Topic: {state["topic"]}
    Research Instruction: {state["task"]}

    Analyse the market based on:

    1. Current market trends
    2. Industry growth
    3. Emerging technologies
    4. Future opportunities
    """

    response = llm.invoke(prompt)

    return {
        "trends": response.content
    }


# Agent 3: Competitor Analysis Agent
def Competitors(state: MarketState):

    prompt = f"""
    You are a Competitor Analysis Agent.

    Market Topic: {state["topic"]}
    Research Instruction: {state["task"]}

    Analyse the market based on:

    1. Major competitors
    2. Competitor products and services
    3. Pricing strategies
    4. Strengths and weaknesses
    """

    response = llm.invoke(prompt)

    return {
        "competitors": response.content
    }


# Agent 4: Customer Analysis Agent
def Customers(state: MarketState):

    prompt = f"""
    You are a Customer Analysis Agent.

    Market Topic: {state["topic"]}
    Research Instruction: {state["task"]}

    Analyse the market based on:

    1. Target customers
    2. Customer preferences
    3. Customer problems and expectations
    4. Demand and buying behaviour
    """

    response = llm.invoke(prompt)

    return {
        "customers": response.content
    }


# Agent 5: Market Intelligence Synthesizer Agent
def Synthesizer(state: MarketState):

    prompt = f"""
    You are a Market Intelligence Synthesizer Agent.

    Combine the findings of all three agents.

    MARKET TRENDS:
    {state["trends"]}

    COMPETITOR ANALYSIS:
    {state["competitors"]}

    CUSTOMER ANALYSIS:
    {state["customers"]}

    Prepare a consolidated Market Analysis Report with:

    1. Market Overview
    2. Important Market Trends
    3. Competitor Insights
    4. Customer Insights
    5. Business Opportunities
    6. Potential Risks
    7. Final Recommendations

    Use clear headings and bullet points.
    """

    response = llm.invoke(prompt)

    return {
        "final_report": response.content
    }


# Create Graph
graph = StateGraph(MarketState)

# Add all five agents
graph.add_node("Coordinator", Coordinator)
graph.add_node("Trends", Trends)
graph.add_node("Competitors", Competitors)
graph.add_node("Customers", Customers)
graph.add_node("Synthesizer", Synthesizer)


# Define workflow
graph.add_edge(START, "Coordinator")

# FAN-OUT: Three agents execute in parallel
graph.add_edge("Coordinator", "Trends")
graph.add_edge("Coordinator", "Competitors")
graph.add_edge("Coordinator", "Customers")

# FAN-IN: Wait for all three agents
graph.add_edge("Trends", "Synthesizer")
graph.add_edge("Competitors", "Synthesizer")
graph.add_edge("Customers", "Synthesizer")

graph.add_edge("Synthesizer", END)


# Compile graph
app = graph.compile()


# ================= STREAMLIT APPLICATION UI ==================

st.markdown("""
<div class="market-hero">
    <div class="section-kicker" style="color:#b8d8ff;">AI-POWERED INTELLIGENCE WORKSPACE</div>
    <h1>MarketMind AI</h1>
    <p>Five specialized agents. One coordinated workflow. Run each specialist independently or launch the complete research team.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("### 🎯 Research Control Center")
st.write(
    "Enter a product, industry, business idea or market segment. "
    "Then choose exactly which agent you want to run. The specialist "
    "agents use the Coordinator's research instructions, and the Synthesizer "
    "combines the three specialist findings into a final report."
)

# Topic input shared by all agent buttons.
topic = st.text_input(
    "Market or industry to analyze",
    value=st.session_state.market_topic,
    placeholder="e.g., Electric vehicle market in India",
    help="Use a specific product, industry or geography for a more focused analysis.",
    key="market_topic_input"
)

# Clear results when the user changes the research topic.
if topic.strip() != st.session_state.get("active_topic", ""):
    st.session_state.active_topic = topic.strip()
    st.session_state.market_topic = topic.strip()
    st.session_state.coordinator_task = ""
    st.session_state.trends_output = ""
    st.session_state.competitors_output = ""
    st.session_state.customers_output = ""
    st.session_state.final_report = ""
    st.session_state.market_result = None

st.divider()

# ================= AGENT STATUS ==============================
st.markdown("### 🧠 Agent Status")
status_cols = st.columns(5)
agent_statuses = [
    ("Coordinator", st.session_state.coordinator_task),
    ("Market Trends", st.session_state.trends_output),
    ("Competitors", st.session_state.competitors_output),
    ("Customers", st.session_state.customers_output),
    ("Synthesizer", st.session_state.final_report),
]

for col, (label, output) in zip(status_cols, agent_statuses):
    with col:
        st.metric(label, "Completed" if output else "Pending")

st.divider()

# ================= COORDINATOR BUTTON ========================
st.markdown("### 1. 📋 Research Coordinator")
st.write(
    "The Coordinator reads your topic and creates a shared research "
    "instruction for the three specialist agents. Run this first."
)

coordinator_col, full_workflow_col = st.columns([1, 1])

with coordinator_col:
    run_coordinator = st.button(
        "📋 Run Coordinator Agent",
        use_container_width=True,
        disabled=not bool(topic.strip()),
        key="run_coordinator"
    )

with full_workflow_col:
    run_full_workflow = st.button(
        "🚀 Run Complete Research Workflow",
        use_container_width=True,
        disabled=not bool(topic.strip()),
        key="run_full_workflow"
    )

if run_coordinator:
    try:
        with st.spinner("📋 Coordinator is preparing research instructions..."):
            coordinator_result = Coordinator({"topic": topic.strip()})

        st.session_state.coordinator_task = coordinator_result["task"]
        # A new coordinator instruction means specialist findings should be rerun.
        st.session_state.trends_output = ""
        st.session_state.competitors_output = ""
        st.session_state.customers_output = ""
        st.session_state.final_report = ""
        st.session_state.market_result = None
        st.success("Coordinator Agent completed. You can now run the specialist agents.")
    except Exception as error:
        st.error(f"Coordinator Agent failed: {error}")

if st.session_state.coordinator_task:
    with st.expander("📋 View Coordinator's Research Instructions", expanded=False):
        st.markdown(st.session_state.coordinator_task)

st.divider()

# ================= SPECIALIST AGENT BUTTONS ==================
st.markdown("### 2. 🔬 Run Specialist Agents")
st.write(
    "Each button below runs only its selected specialist agent. "
    "The Coordinator must run first because these agents use its research instructions."
)

trends_col, competitors_col, customers_col = st.columns(3)

with trends_col:
    with st.container(border=True):
        st.markdown("#### 📈 Market Trends Agent")
        st.caption("Studies industry growth, current trends, emerging technologies and future opportunities.")
        run_trends = st.button(
            "Run Trends Agent",
            use_container_width=True,
            disabled=not bool(st.session_state.coordinator_task),
            key="run_trends"
        )

with competitors_col:
    with st.container(border=True):
        st.markdown("#### 🏢 Competitor Agent")
        st.caption("Examines major competitors, products, pricing strategies, strengths and weaknesses.")
        run_competitors = st.button(
            "Run Competitor Agent",
            use_container_width=True,
            disabled=not bool(st.session_state.coordinator_task),
            key="run_competitors"
        )

with customers_col:
    with st.container(border=True):
        st.markdown("#### 👥 Customer Agent")
        st.caption("Explores target customers, preferences, customer problems and buying behaviour.")
        run_customers = st.button(
            "Run Customer Agent",
            use_container_width=True,
            disabled=not bool(st.session_state.coordinator_task),
            key="run_customers"
        )

if run_trends:
    try:
        with st.spinner("📈 Market Trends Agent is analyzing the industry..."):
            trends_result = Trends({
                "topic": topic.strip(),
                "task": st.session_state.coordinator_task
            })
        st.session_state.trends_output = trends_result["trends"]
        st.session_state.final_report = ""
        st.success("Market Trends Agent completed successfully.")
    except Exception as error:
        st.error(f"Market Trends Agent failed: {error}")

if run_competitors:
    try:
        with st.spinner("🏢 Competitor Agent is reviewing the competitive landscape..."):
            competitors_result = Competitors({
                "topic": topic.strip(),
                "task": st.session_state.coordinator_task
            })
        st.session_state.competitors_output = competitors_result["competitors"]
        st.session_state.final_report = ""
        st.success("Competitor Analysis Agent completed successfully.")
    except Exception as error:
        st.error(f"Competitor Analysis Agent failed: {error}")

if run_customers:
    try:
        with st.spinner("👥 Customer Agent is analyzing customer needs and behaviour..."):
            customers_result = Customers({
                "topic": topic.strip(),
                "task": st.session_state.coordinator_task
            })
        st.session_state.customers_output = customers_result["customers"]
        st.session_state.final_report = ""
        st.success("Customer Analysis Agent completed successfully.")
    except Exception as error:
        st.error(f"Customer Analysis Agent failed: {error}")

st.divider()

# ================= SYNTHESIZER BUTTON ========================
st.markdown("### 3. 📝 Market Intelligence Synthesizer")
st.write(
    "Once all three specialist agents have completed their analysis, "
    "the Synthesizer can combine their findings into a consolidated market report."
)

specialists_ready = all([
    st.session_state.trends_output,
    st.session_state.competitors_output,
    st.session_state.customers_output
])

run_synthesizer = st.button(
    "📝 Run Synthesizer Agent",
    use_container_width=True,
    disabled=not specialists_ready,
    key="run_synthesizer"
)

if not specialists_ready:
    st.caption("Complete the Trends, Competitor and Customer agents to enable the Synthesizer.")

if run_synthesizer:
    try:
        with st.spinner("📝 Synthesizer is combining the specialist findings into your final report..."):
            synthesis_result = Synthesizer({
                "topic": topic.strip(),
                "trends": st.session_state.trends_output,
                "competitors": st.session_state.competitors_output,
                "customers": st.session_state.customers_output
            })
        st.session_state.final_report = synthesis_result["final_report"]
        st.success("Final Market Intelligence Report generated successfully.")
    except Exception as error:
        st.error(f"Synthesizer Agent failed: {error}")

# ================= COMPLETE LANGGRAPH WORKFLOW ===============
if run_full_workflow:
    try:
        with st.spinner(
            "The complete research team is working: coordinating agents, "
            "analyzing trends, reviewing competitors and understanding customers..."
        ):
            result = app.invoke({
                "topic": topic.strip()
            })

        st.session_state.market_result = result
        st.session_state.market_topic = topic.strip()
        st.session_state.coordinator_task = result["task"]
        st.session_state.trends_output = result["trends"]
        st.session_state.competitors_output = result["competitors"]
        st.session_state.customers_output = result["customers"]
        st.session_state.final_report = result["final_report"]
        st.success("Complete market research workflow finished successfully.")

    except Exception as error:
        st.error(f"The complete research workflow failed: {error}")

# ================= DISPLAY INDIVIDUAL AGENT RESULTS ===========
outputs_available = any([
    st.session_state.coordinator_task,
    st.session_state.trends_output,
    st.session_state.competitors_output,
    st.session_state.customers_output,
    st.session_state.final_report
])

if outputs_available:
    st.divider()
    st.markdown('<div class="section-kicker">AGENT OUTPUTS</div>', unsafe_allow_html=True)
    st.subheader(f"Research Results: {topic.strip() or st.session_state.market_topic}")

    tab_coordinator, tab_trends, tab_competitors, tab_customers, tab_final = st.tabs([
        "📋 Coordinator",
        "📈 Trends",
        "🏢 Competitors",
        "👥 Customers",
        "📑 Final Report"
    ])

    with tab_coordinator:
        if st.session_state.coordinator_task:
            st.markdown("### Coordinator Research Instructions")
            st.markdown(st.session_state.coordinator_task)
        else:
            st.info("Run the Coordinator Agent to see its research instructions.")

    with tab_trends:
        if st.session_state.trends_output:
            st.markdown("### Market Trends Analysis")
            st.markdown(st.session_state.trends_output)
        else:
            st.info("Run the Market Trends Agent to see its analysis.")

    with tab_competitors:
        if st.session_state.competitors_output:
            st.markdown("### Competitor Analysis")
            st.markdown(st.session_state.competitors_output)
        else:
            st.info("Run the Competitor Agent to see its analysis.")

    with tab_customers:
        if st.session_state.customers_output:
            st.markdown("### Customer Analysis")
            st.markdown(st.session_state.customers_output)
        else:
            st.info("Run the Customer Agent to see its analysis.")

    with tab_final:
        if st.session_state.final_report:
            st.markdown("### Consolidated Market Intelligence Report")
            st.markdown(st.session_state.final_report)
            st.download_button(
                label="⬇️ Download Final Report",
                data=st.session_state.final_report,
                file_name="market_analysis_report.md",
                mime="text/markdown"
            )
        else:
            st.info("Run the Synthesizer Agent after all three specialist agents complete.")

    with st.expander("🔗 View LangGraph Workflow Structure"):
        try:
            graph_structure = app.get_graph().draw_ascii()
            st.code(graph_structure, language="text")
        except Exception as graph_error:
            st.info(
                "The graph workflow is available, but ASCII visualization "
                "requires the optional 'grandalf' package."
            )
            st.caption(str(graph_error))

else:
    st.info(
        "Enter a market topic, run the Coordinator first, then choose "
        "which specialist agent you want to execute. You can also run "
        "the complete LangGraph workflow with one click."
    )

st.divider()
st.caption("MarketMind AI • Multi-Agent Market Research System")
