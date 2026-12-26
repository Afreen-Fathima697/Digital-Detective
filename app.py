import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from dsa.stack import Stack
from dsa.queue import Queue
from dsa.linked_list import LinkedList
from dsa.bst import BinarySearchTree
from dsa.graph import Graph
from algorithms.traversal import bfs, dfs
from algorithms.search_sort import merge_sort, binary_search
from ai_engine.assistant import summarize_text, find_possible_contradictions, answer_question
from database import initialize, load_case, list_cases
from modules.solutions import SOLUTIONS

# ---------------------------------------------------------
# DIGITAL DETECTIVE — redesigned Streamlit interface
# Keeps the existing database, AI helper and DSA modules.
# ---------------------------------------------------------

st.set_page_config(
    page_title="Digital Detective | Investigation Command",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="expanded",
)

initialize()

available_cases = list_cases()

case_options = {
    item["title"]: item["id"]
    for item in available_cases
}

selected_title = st.sidebar.selectbox(
    "SELECT CASE",
    list(case_options.keys())
)

selected_case_id = case_options[selected_title]

case = load_case(selected_case_id)


def inject_theme():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Orbitron:wght@500;600;700&display=swap');

        :root {
            --bg: #050b18;
            --panel: #09152a;
            --panel2: #0c1b33;
            --line: #173b61;
            --cyan: #28c7ff;
            --red: #ff365f;
            --muted: #91a8c5;
            --white: #edf6ff;
        }
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }
        .stApp {
            background:
                radial-gradient(circle at 80% 0%, rgba(0,150,255,.12), transparent 28%),
                radial-gradient(circle at 10% 15%, rgba(255,35,85,.08), transparent 25%),
                var(--bg);
            color: var(--white);
        }
        [data-testid="stHeader"] { background: rgba(5,11,24,.88); }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #071226 0%, #050b18 100%);
            border-right: 1px solid #17436b;
        }
        [data-testid="stSidebar"] > div:first-child { padding-top: 1.2rem; }
        [data-testid="stSidebar"] [data-testid="stRadio"] label {
            border-radius: 10px;
            padding: 8px 10px;
            margin: 2px 0;
        }
        [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
            background: rgba(40,199,255,.10);
        }
        .block-container { padding-top: 1.2rem; padding-bottom: 3rem; max-width: 1600px; }
        h1, h2, h3 { color: var(--white) !important; }
        h1 { letter-spacing: -.7px; }
        p, li, label, .stMarkdown { color: #d7e6f8; }
        .eyebrow {
            color: var(--cyan); font-family: 'Orbitron', sans-serif;
            letter-spacing: 2px; font-size: .70rem; text-transform: uppercase;
        }
        .brand {
            text-align:center; padding: 8px 4px 20px;
            border-bottom: 1px solid #173b61; margin-bottom: 18px;
        }
        .brand-icon {
            width:76px;height:76px;border-radius:50%;margin:0 auto 10px;
            display:flex;align-items:center;justify-content:center;
            font-size:40px;background:radial-gradient(circle,#173d66,#071226 68%);
            border:2px solid var(--red);box-shadow:0 0 22px rgba(255,54,95,.35);
        }
        .brand-name {
            font-family:'Orbitron',sans-serif;font-size:1.12rem;font-weight:700;
            line-height:1.35;color:#fff;letter-spacing:1px;
        }
        .brand-tag { color:var(--muted);font-size:.72rem;margin-top:7px; }
        .topline {
            display:flex;flex-wrap:wrap;gap:18px;align-items:center;
            padding:10px 15px;margin-bottom:16px;border:1px solid var(--line);
            border-radius:13px;background:rgba(8,20,39,.82);color:#dcecff;
            font-size:.84rem;
        }
        .status-dot {
            display:inline-block;width:9px;height:9px;border-radius:50%;
            background:var(--red);box-shadow:0 0 12px var(--red);margin-right:7px;
        }
        .hero {
            min-height:205px;padding:25px 28px;border:1px solid #20547d;
            border-radius:18px;position:relative;overflow:hidden;
            background:
              radial-gradient(circle at 88% 50%,rgba(40,199,255,.18),transparent 25%),
              linear-gradient(105deg,rgba(9,21,42,.98),rgba(8,29,52,.92));
            box-shadow:0 12px 35px rgba(0,0,0,.22);
        }
        .hero:after {
            content:'◆';position:absolute;right:7%;top:18%;font-size:100px;
            color:rgba(40,199,255,.12);text-shadow:0 0 35px rgba(40,199,255,.2);
        }
        .hero h1 {font-size:2rem;margin:.35rem 0 .55rem;}
        .hero p {max-width:720px;color:#c5d7eb;margin:0;line-height:1.6;}
        .panel {
            background:linear-gradient(145deg,rgba(12,27,51,.96),rgba(7,17,34,.96));
            border:1px solid var(--line);border-radius:16px;padding:16px 17px;
            box-shadow:0 8px 24px rgba(0,0,0,.18);margin-bottom:14px;
        }
        .panel-title {
            font-weight:700;font-size:1.02rem;color:#f0f7ff;margin-bottom:12px;
        }
        .metric-card {
            background:linear-gradient(145deg,#0d2340,#09162b);
            border:1px solid #1b4b72;border-radius:15px;padding:16px;
            text-align:center;min-height:105px;
        }
        .metric-number {
            font-family:'Orbitron',sans-serif;font-size:1.8rem;font-weight:700;
            color:#fff;margin:5px 0;
        }
        .metric-label {font-size:.78rem;color:#9eb5d1;}
        .suspect-card {
            background:linear-gradient(160deg,#102440,#09172b);
            border:1px solid #205078;border-radius:13px;padding:13px;
            min-height:135px;margin-bottom:10px;
        }
        .avatar {
            width:43px;height:43px;border-radius:50%;display:flex;align-items:center;
            justify-content:center;background:#102f50;border:2px solid var(--cyan);
            color:#fff;font-weight:800;margin-bottom:9px;
        }
        .suspect-name {font-weight:700;color:#f3f8ff;}
        .suspect-role {font-size:.78rem;color:#9db4d0;margin-top:3px;}
        .event-row {
            display:flex;gap:13px;align-items:flex-start;padding:9px 2px;
            border-bottom:1px solid rgba(42,83,120,.35);
        }
        .event-time {color:#ff5475;font-weight:700;min-width:52px;font-variant-numeric:tabular-nums;}
        .event-text {color:#dce9f8;font-size:.86rem;}
        .evidence-chip {
            background:#0d2340;border:1px solid #1d4b72;border-radius:10px;
            padding:13px;text-align:center;min-height:85px;margin-bottom:9px;
            color:#dcecff;font-size:.82rem;
        }
        .ai-bubble {
            background:#102746;border:1px solid #25517b;border-radius:12px;
            padding:12px;color:#e8f4ff;font-size:.85rem;line-height:1.55;
        }
        .ai-label {color:var(--cyan);font-size:.72rem;font-weight:700;letter-spacing:1px;}
        .report-panel {
            border:1px solid #73304b;border-radius:14px;padding:14px;
            background:linear-gradient(145deg,#20152a,#0b172b);
        }
        div.stButton > button, div.stDownloadButton > button {
            background:linear-gradient(100deg,#123b62,#0b2745);
            color:#eaf7ff;border:1px solid #2387bb;border-radius:10px;
            font-weight:600;transition:all .2s ease;
        }
        div.stButton > button:hover, div.stDownloadButton > button:hover {
            border-color:var(--cyan);color:#fff;box-shadow:0 0 15px rgba(40,199,255,.22);
        }
        div[data-testid="stTextInput"] input, div[data-testid="stTextArea"] textarea,
        div[data-testid="stSelectbox"] > div > div {
            background:#091a31 !important;color:#eef7ff !important;
            border-color:#245078 !important;border-radius:9px !important;
        }
        [data-testid="stMetric"] {
            background:#0b1d35;border:1px solid #1b456c;padding:13px;
            border-radius:13px;
        }
        [data-testid="stDataFrame"], [data-testid="stTable"] {
            border:1px solid #1c456b;border-radius:12px;overflow:hidden;
        }
        hr {border-color:#183a5d;}
        .small-muted {color:#8fa9c7;font-size:.76rem;}
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_theme()


def build_graph(data):
    graph_obj = Graph()
    for suspect in data["suspects"]:
        graph_obj.add_node(suspect["name"])
    for item in data["evidence"]:
        graph_obj.add_node(item["title"])
        for related in item["related"]:
            graph_obj.add_edge(item["title"], related)
    return graph_obj


graph = build_graph(case)

# Sidebar / navigation
st.sidebar.markdown(
    """
    <div class="brand">
      <div class="brand-icon">🕵️</div>
      <div class="brand-name">DIGITAL<br>DETECTIVE</div>
      <div class="brand-tag">INVESTIGATE • ANALYSE • SOLVE</div>
    </div>
    """,
    unsafe_allow_html=True,
)
pages = [
    "Case Overview", "Suspects", "Evidence Explorer", "Relationship Graph",
    "Timeline Reconstruction", "AI Detective", "DSA Lab", "Final Report"
]
page_icons = {
    "Case Overview": "⌂", "Suspects": "♟", "Evidence Explorer": "▣",
    "Relationship Graph": "⌘", "Timeline Reconstruction": "◷",
    "AI Detective": "✧", "DSA Lab": "⌘", "Final Report": "▤",
}
page = st.sidebar.radio(
    "INVESTIGATION",
    pages,
    format_func=lambda p: f"{page_icons[p]}   {p}",
    label_visibility="visible",
)
st.sidebar.markdown("---")
st.sidebar.markdown(
    '<div class="small-muted">INVESTIGATION STATUS</div>'
    '<div style="font-size:1.35rem;font-weight:800;color:#39df87;margin:8px 0;">● ACTIVE CASE</div>'
    '<div class="small-muted">Educational simulator • Fictional case data</div>',
    unsafe_allow_html=True,
)

# Shared top bar
st.markdown(
    f"""
    <div class="topline">
      <span><i class="status-dot"></i>Case Status: <b style="color:#ff5475;">{case.get('status','Open')}</b></span>
      <span>▦ &nbsp; Investigation file</span>
      <span>◷ &nbsp; Evidence-led review</span>
      <span style="margin-left:auto;color:#70d9ff;">DIGITAL DETECTIVE / COMMAND</span>
    </div>
    """,
    unsafe_allow_html=True,
)


def page_heading(title, subtitle=None):
    st.markdown(f'<div class="eyebrow">DIGITAL DETECTIVE / INVESTIGATION</div>', unsafe_allow_html=True)
    st.title(title)
    if subtitle:
        st.caption(subtitle)

def verdict_animation(message, attempt):
    st.markdown(f"""
    <style>
    .verdict-stage {{
        position: relative;
        height: 260px;
        overflow: hidden;
        border-radius: 12px;
        background: radial-gradient(ellipse, #5b421c, #100b08 75%);
        border: 2px solid #c9a45b;
        margin: 22px 0;
    }}

    .verdict-message {{
        position: absolute;
        inset: 0;
        display: flex;
        align-items: center;
        justify-content: center;
        text-align: center;
        padding: 25px;
        color: #ffe6a0;
        font-size: 27px;
        font-weight: 900;
        opacity: 0;
        animation: revealMessage 1s ease forwards;
        animation-delay: 1.5s;
    }}

    .curtain {{
        position: absolute;
        top: 0;
        bottom: 0;
        width: 51%;
        z-index: 2;
        background:
            repeating-linear-gradient(90deg, #420000 0px, #a00012 15px, #500008 30px);
        box-shadow: inset 0 0 35px #260000;
    }}

    .curtain-left {{
        left: 0;
        animation: openLeft 2.5s ease-in-out forwards;
    }}

    .curtain-right {{
        right: 0;
        animation: openRight 2.5s ease-in-out forwards;
    }}

    .stage-top {{
        position: absolute;
        z-index: 3;
        top: 0;
        left: 0;
        right: 0;
        height: 18px;
        background: linear-gradient(#f3d58b, #98702d);
    }}

    @keyframes openLeft {{
        from {{ transform: translateX(0); }}
        to {{ transform: translateX(-103%); }}
    }}

    @keyframes openRight {{
        from {{ transform: translateX(0); }}
        to {{ transform: translateX(103%); }}
    }}

    @keyframes revealMessage {{
        from {{ opacity: 0; transform: scale(.8); }}
        to {{ opacity: 1; transform: scale(1); }}
    }}
    </style>

    <div class="verdict-stage">
        <div class="verdict-message">{message}</div>
        <div class="curtain curtain-left"></div>
        <div class="curtain curtain-right"></div>
        <div class="stage-top"></div>
    </div>
    """, unsafe_allow_html=True)

def render_suspect_card(suspect, index):
    initials = "".join(part[0] for part in suspect["name"].split()[:2]).upper()
    st.markdown(
        f"""
        <div class="suspect-card">
          <div class="avatar">{initials}</div>
          <div class="suspect-name">{suspect['name']}</div>
          <div class="suspect-role">{suspect['role']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_timeline(events, compact=False):
    ordered = merge_sort(events, key=lambda x: x["time"])
    for event in ordered:
        time_value = event["time"]
        short_time = time_value[-5:] if len(time_value) >= 5 else time_value
        st.markdown(
            f'<div class="event-row"><div class="event-time">{short_time}</div>'
            f'<div class="event-text">{event["event"]}</div></div>',
            unsafe_allow_html=True,
        )


def render_graph(data_graph, height=310):
    import networkx as nx
    edges = []
    for node, neighbors in data_graph.adj.items():
        for neighbor in neighbors:
            if (neighbor, node) not in edges:
                edges.append((node, neighbor))
    nx_graph = nx.Graph()
    nx_graph.add_edges_from(edges)
    if not nx_graph.nodes:
        st.info("No relationship data is available for this case.")
        return
    positions = nx.spring_layout(nx_graph, seed=7)
    edge_x, edge_y = [], []
    for source, target in nx_graph.edges():
        x0, y0 = positions[source]
        x1, y1 = positions[target]
        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])
    edge_trace = go.Scatter(
        x=edge_x, y=edge_y, mode="lines",
        line=dict(width=1.3, color="#245578"), hoverinfo="none",
    )
    node_x, node_y, labels = [], [], []
    for node in nx_graph.nodes():
        x, y = positions[node]
        node_x.append(x)
        node_y.append(y)
        labels.append(node)
    node_trace = go.Scatter(
        x=node_x, y=node_y, mode="markers+text", text=labels,
        textposition="bottom center", hovertext=labels, hoverinfo="text",
        textfont=dict(size=9, color="#dcecff"),
        marker=dict(size=15, color="#22bde9", line=dict(width=1.5, color="#dff8ff")),
    )
    fig = go.Figure(data=[edge_trace, node_trace])
    fig.update_layout(
        showlegend=False, height=height, margin=dict(l=5, r=5, t=5, b=5),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#eaf5ff"),
        xaxis=dict(visible=False), yaxis=dict(visible=False),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


# ---------------------------------------------------------
# CASE OVERVIEW — dashboard landing page
# ---------------------------------------------------------
if page == "Case Overview":
    c1, c2 = st.columns([2.25, 1])
    with c1:
        st.markdown(
            f"""
            <div class="hero">
              <div class="eyebrow">ACTIVE INVESTIGATION / CASE FILE 001</div>
              <h1>{case['title']} <span style="color:#35caff;">◆</span></h1>
              <p>{case['summary']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        m1, m2, m3 = st.columns(3)
        for col, number, label in [
            (m1, len(case["suspects"]), "SUSPECTS"),
            (m2, len(case["evidence"]), "EVIDENCE"),
            (m3, len(case["events"]), "EVENTS"),
        ]:
            with col:
                st.markdown(
                    f'<div class="metric-card"><div class="metric-number">{number}</div>'
                    f'<div class="metric-label">{label}</div></div>',
                    unsafe_allow_html=True,
                )

    st.write("")
    left, middle, right = st.columns([1.35, 1.2, 1.05], gap="medium")

    with left:
        st.markdown('<div class="panel-title">♟ &nbsp; Suspects</div>', unsafe_allow_html=True)
        suspect_cols = st.columns(2)
        for i, suspect in enumerate(case["suspects"]):
            with suspect_cols[i % 2]:
                render_suspect_card(suspect, i)
        st.caption("Profiles are based on the fictional case records.")

    with middle:
        st.markdown('<div class="panel-title">⌘ &nbsp; Relationship Graph</div>', unsafe_allow_html=True)
        render_graph(graph, height=280)
        st.caption("Connections indicate recorded associations, not guilt.")

    with right:
        st.markdown(
            '<div class="panel-title">✧ &nbsp; AI Detective <span style="color:#39df87;font-size:.72rem;">● LOCAL</span></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="ai-bubble"><span class="ai-label">CASE ASSISTANT</span><br>'
            'Ask a question about the evidence, suspects or timeline. Answers are grounded in available case records.</div>',
            unsafe_allow_html=True,
        )
        dashboard_question = st.text_input(
            "Ask about this case",
            placeholder="e.g. Which records mention Alex?",
            label_visibility="collapsed",
            key="dashboard_question",
        )
        if st.button("Investigate question", key="dashboard_ask", use_container_width=True):
            if dashboard_question.strip():
                st.write(answer_question(dashboard_question, case))
            else:
                st.warning("Enter a question first.")
        st.markdown('<div class="small-muted">The assistant does not determine guilt.</div>', unsafe_allow_html=True)

    st.write("")
    lower_left, lower_middle, lower_right = st.columns([1.05, 1.55, 1.15], gap="medium")
    with lower_left:
        st.markdown('<div class="panel-title">▣ &nbsp; Evidence Explorer</div>', unsafe_allow_html=True)
        for item in case["evidence"][:6]:
            st.markdown(
                f'<div class="evidence-chip">▤<br><b>{item["title"]}</b></div>',
                unsafe_allow_html=True,
            )
        if len(case["evidence"]) > 6:
            st.caption(f"+ {len(case['evidence']) - 6} more records")
    with lower_middle:
        st.markdown('<div class="panel-title">◷ &nbsp; Timeline Reconstruction</div>', unsafe_allow_html=True)
        render_timeline(case["events"])
    with lower_right:
        st.markdown('<div class="panel-title">▤ &nbsp; Final Investigation Report</div>', unsafe_allow_html=True)
        st.markdown(
            f"""
            <div class="report-panel">
              <div style="font-size:2rem;">📄</div>
              <b>Case: {case['title']}</b><br>
              <span class="small-muted">Status: {case.get('status','Open')}</span><br>
              <span class="small-muted">Conclusion: Under investigation</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open Final Report", use_container_width=True):
            st.session_state["open_report_notice"] = True
        if st.session_state.get("open_report_notice"):
            st.info("Choose Final Report from the sidebar to review and download the full report.")

    st.info("All names, records and events in this demonstration are fictional. Review evidence carefully and distinguish recorded facts from assumptions.")

# ---------------------------------------------------------
# SUSPECTS
# ---------------------------------------------------------
elif page == "Suspects":
    page_heading("Suspect Profiles", "Review each person's role and the records associated with them.")
    cols = st.columns(2)
    for i, suspect in enumerate(case["suspects"]):
        with cols[i % 2]:
            with st.container(border=True):
                render_suspect_card(suspect, i)
                st.write(suspect["description"])
                connected = [
                    e["title"] for e in case["evidence"]
                    if suspect["name"] in e["related"]
                ]
                st.markdown("**Related evidence**")
                st.write(", ".join(connected) if connected else "No direct record found.")
    st.caption("A person's presence in a record does not establish responsibility.")

# ---------------------------------------------------------
# EVIDENCE EXPLORER
# ---------------------------------------------------------
elif page == "Evidence Explorer":
    page_heading("Evidence Explorer", "Inspect individual records and their recorded associations.")
    selected = st.selectbox(
        "Choose evidence",
        [e["id"] for e in case["evidence"]],
        format_func=lambda x: next(e["title"] for e in case["evidence"] if e["id"] == x),
    )
    item = next(e for e in case["evidence"] if e["id"] == selected)
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.subheader(item["title"])
    st.caption(f'{item["id"]}  •  {item["type"]}  •  Source: {item["source"]}')
    st.write(item["description"])
    st.markdown("**Related entities**")
    for entity in item["related"]:
        st.markdown(f"- {entity}")
    st.markdown("</div>", unsafe_allow_html=True)
    st.subheader("✧ AI-assisted summary")
    st.success(summarize_text(item["description"]))

# ---------------------------------------------------------
# RELATIONSHIP GRAPH
# ---------------------------------------------------------
elif page == "Relationship Graph":
    page_heading("Suspect–Evidence Relationship Graph", "Explore links between people, records and locations.")
    st.caption("Nodes represent people, records and locations. Edges represent recorded associations, not guilt.")
    render_graph(graph, height=560)
    start = st.selectbox("Explore connections from", graph.nodes())
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**BFS — breadth-first traversal**")
        st.code(" → ".join(bfs(graph, start)))
    with col2:
        st.markdown("**DFS — depth-first traversal**")
        st.code(" → ".join(dfs(graph, start)))

# ---------------------------------------------------------
# TIMELINE
# ---------------------------------------------------------
elif page == "Timeline Reconstruction":
    page_heading("Timeline Reconstruction", "Events are ordered by timestamp using the custom Merge Sort implementation.")
    ordered = merge_sort(case["events"], key=lambda x: x["time"])
    render_timeline(ordered)
    st.subheader("Event records")
    st.dataframe(pd.DataFrame(ordered), use_container_width=True, hide_index=True)
    st.subheader("Binary Search")
    target = st.selectbox("Find event by timestamp", [e["time"] for e in ordered])
    idx = binary_search(ordered, target, key=lambda x: x["time"])
    if idx >= 0:
        st.success(f"Found: {ordered[idx]['event']}")

# ---------------------------------------------------------
# AI DETECTIVE
# ---------------------------------------------------------
elif page == "AI Detective":
    page_heading("AI Detective Assistant", "Evidence-grounded local assistant. It retrieves matching case records and does not invent missing facts.")
    question = st.text_input("Ask a question about this case", placeholder="Which records mention Alex or the camera?")
    if st.button("Investigate", type="primary") and question:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.write(answer_question(question, case))
        st.markdown("</div>", unsafe_allow_html=True)
    st.divider()
    st.subheader("Possible statement inconsistencies")
    statements = [e["description"] for e in case["evidence"] if e["type"] == "Witness statement"]
    findings = find_possible_contradictions(statements)
    if findings:
        for finding in findings:
            with st.container(border=True):
                st.warning(finding["reason"])
                st.write("**Statement A:** " + finding["statement_a"])
                st.write("**Statement B:** " + finding["statement_b"])
    else:
        st.info("No possible inconsistencies were flagged by the current heuristic.")
    st.caption("A flagged inconsistency is only a prompt for human review, not proof of deception.")

# ---------------------------------------------------------
# DSA LAB
# ---------------------------------------------------------


elif page == "DSA Lab":
    page_heading(
        "Data Structures Demonstration Lab",
        "Explore the custom data structures and algorithms used by Digital Detective."
    )

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Stack", "Queue", "Linked List", "BST"]
    )

    # ---------------- STACK ----------------
    with tab1:
        st.subheader("Investigation Action History")

        st.write(
            "Stack follows LIFO (Last In, First Out). "
            "The most recently added action is removed first."
        )

        if "dsa_action_stack" not in st.session_state:
            st.session_state.dsa_action_stack = Stack()

        stack = st.session_state.dsa_action_stack

        action = st.text_input(
            "Enter an investigation action",
            placeholder="Example: Reviewed Witness Statement A",
            key="stack_action_input"
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Push Action", width="stretch"):
                if action.strip():
                    stack.push(action.strip())
                    st.success("Action added to the Stack!")
                else:
                    st.warning("Please enter an action first.")

        with col2:
            if st.button("Undo Last Action", width="stretch"):
                removed = stack.pop()

                if removed is not None:
                    st.success(f"Undone action: {removed}")
                else:
                    st.warning("There are no actions to undo.")

        st.markdown("**Current Stack Contents (Bottom → Top)**")

        if len(stack) > 0:
            st.code(
                "\n".join(
                    f"{i + 1}. {item}"
                    for i, item in enumerate(stack._items)
                )
            )
            st.info(f"Total actions: {len(stack)}")
            st.caption(f"Top of Stack: {stack.peek()}")
        else:
            st.info("The Stack is currently empty.")

    # ---------------- QUEUE ----------------
    with tab2:
        st.subheader("Evidence Processing Queue")

        st.write(
            "Queue follows FIFO (First In, First Out). "
            "The earliest added evidence is processed first."
        )

        if "dsa_evidence_queue" not in st.session_state:
            st.session_state.dsa_evidence_queue = Queue()

        if "dsa_processed_evidence" not in st.session_state:
            st.session_state.dsa_processed_evidence = []

        queue = st.session_state.dsa_evidence_queue

        evidence_options = [
            f"Evidence {item['id']}"
            for item in case["evidence"]
        ]

        selected = st.selectbox(
            "Select evidence to add",
            evidence_options,
            key="queue_evidence_select"
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Add to Queue", width="stretch"):
                queue.enqueue(selected)
                st.success(f"{selected} added to Queue!")

        with col2:
            if st.button("Process Next Evidence", width="stretch"):
                processed = queue.dequeue()

                if processed is not None:
                    st.session_state.dsa_processed_evidence.append(
                        processed
                    )
                    st.success(f"Processed: {processed}")
                else:
                    st.warning("The Queue is empty!")

        st.markdown("**Current Pending Queue (Front → Rear)**")

        if len(queue) > 0:
            st.code(" → ".join(queue._items))
            st.info(f"Pending evidence: {len(queue)}")
        else:
            st.info("The Queue is currently empty.")

        st.markdown("**Processed Evidence**")

        if st.session_state.dsa_processed_evidence:
            st.write(
                " → ".join(
                    st.session_state.dsa_processed_evidence
                )
            )
        else:
            st.caption("No evidence processed yet.")

    # ---------------- LINKED LIST ----------------
    with tab3:
        st.subheader("Investigation History")

        st.write(
            "A Linked List stores investigation actions "
            "sequentially using connected nodes."
        )

        linked_list = LinkedList()

        history = [
            "Case opened",
            "Evidence reviewed",
            "Timeline checked"
        ]

        for item in history:
            linked_list.append(item)

        st.markdown("**Linked List Traversal**")
        st.code(" → ".join(linked_list.to_list()))
        st.info(f"Total nodes: {len(linked_list)}")

    # ---------------- BST ----------------
    with tab4:
        st.subheader("Timeline Binary Search Tree")

        st.write(
            "The BST stores events using timestamp keys. "
            "In-order traversal displays events chronologically."
        )

        bst = BinarySearchTree()

        for event in case["events"]:
            key = int(event["time"][-5:].replace(":", ""))
            bst.insert(key, event["event"])

        st.markdown("**In-order Traversal (Chronological Order)**")

        st.code(
            "\n".join(
                f"{key}: {value}"
                for key, value in bst.inorder()
            )
        )

        search_time = st.text_input(
            "Search event by time (HHMM)",
            placeholder="Example: 1935",
            key="bst_search_time"
        )

        if st.button("Search Event"):
            if search_time.isdigit() and len(search_time) == 4:
                result = bst.search(int(search_time))

                if result is not None:
                    st.success(f"Event found: {result}")
                else:
                    st.warning("No event found at that time.")
            else:
                st.warning("Enter a valid four-digit time, like 1935.")

    # ---------------- GRAPH ALGORITHMS ----------------
    st.subheader("Graph Algorithms")

    st.write(
        "Explore connections between suspects, evidence "
        "and locations using BFS and DFS."
    )

    chosen = st.selectbox(
        "Choose a starting node",
        graph.nodes(),
        key="dsa_start"
    )

    a, b = st.columns(2)

    with a:
        st.markdown("**Breadth-First Search (BFS)**")
        st.code(" → ".join(bfs(graph, chosen)))

    with b:
        st.markdown("**Depth-First Search (DFS)**")
        st.code(" → ".join(dfs(graph, chosen)))

    # ---------------- COMPLEXITY ----------------
    st.subheader("Algorithm Complexity")

    st.table(
        pd.DataFrame(
            [
                ["BFS", "O(V + E)", "O(V)"],
                ["DFS", "O(V + E)", "O(V)"],
                ["Merge Sort", "O(n log n)", "O(n)"],
                ["Binary Search", "O(log n)", "O(1)"],
                ["BST Search", "Average O(log n)", "O(h)"],
            ],
            columns=["Algorithm", "Time Complexity", "Space Complexity"]
        )
    )

# ---------------------------------------------------------
# FINAL REPORT
# ---------------------------------------------------------
elif page == "Final Report":
    page_heading("Final Investigation Report", "Compile the available records into a downloadable case summary.")
    st.markdown(
        f'<div class="panel"><div class="eyebrow">CASE FILE</div>'
        f'<h2>{case["title"]}</h2><b>Status:</b> {case["status"]}<br>'
        f'<p>{case["summary"]}</p></div>',
        unsafe_allow_html=True,
    )
    st.subheader("Suspects")
    for suspect in case["suspects"]:
        st.write(f"- **{suspect['name']}** — {suspect['role']}")
    st.subheader("Evidence reviewed")
    for item in case["evidence"]:
        st.write(f"- **{item['title']}**: {item['description']}")
    st.subheader("Chronological events")
    ordered_events = merge_sort(case["events"], key=lambda x: x["time"])
    for event in ordered_events:
        st.write(f"- {event['time']} — {event['event']}")
    st.subheader("Investigator's conclusion")
    conclusion = st.text_area(
        "Enter your evidence-based conclusion",
        placeholder="Explain what the evidence supports, what remains uncertain, and what should be investigated next.",
        height=130,
    )
    report = [
        "DIGITAL DETECTIVE — INVESTIGATION REPORT",
        f"Case: {case['title']}",
        f"Status: {case['status']}",
        "",
        case["summary"],
        "",
        "SUSPECTS",
    ]
    report += [f"- {s['name']} ({s['role']})" for s in case["suspects"]]
    report += ["", "EVIDENCE"]
    report += [f"- {e['title']}: {e['description']}" for e in case["evidence"]]
    report += ["", "TIMELINE"]
    report += [f"- {e['time']}: {e['event']}" for e in ordered_events]
    report += ["", "INVESTIGATOR CONCLUSION", conclusion or "Not entered."]
    st.download_button(
        "⬇  Download investigation report (.txt)",
        "\n".join(report),
        file_name="digital_detective_report.txt",
        mime="text/plain",
        use_container_width=True,
    )
    st.divider()
    st.subheader("⚖️ Final Verdict")

    verdict_key = f"verdict_{case['id']}"
    attempts_key = f"attempts_{case['id']}"

    if verdict_key not in st.session_state:
        st.session_state[verdict_key] = None

    if attempts_key not in st.session_state:
        st.session_state[attempts_key] = 0

    st.write("Study the evidence and identify the person responsible.")

    guess = st.text_input(
        "Who is the culprit?",
        placeholder="Enter the full suspect name...",
        key=f"guess_{case['id']}"
    )

    if st.button("⚡ SUBMIT VERDICT", key=f"submit_{case['id']}"):
        

        if not guess.strip():
            st.warning("Please enter a suspect's name first.")
        else:
            st.session_state[attempts_key] += 1

            correct_answer = SOLUTIONS[case["id"]]["culprit"]

            if guess.strip().casefold() == correct_answer.casefold():
                st.session_state[verdict_key] = "correct"
            else:
                st.session_state[verdict_key] = "wrong"
    if st.session_state[verdict_key] == "wrong":
        verdict_animation(
            "YOUR ACCUSATION IS INCORRECT!<br>TRY AGAIN!",
            st.session_state[attempts_key]
        )

    elif st.session_state[verdict_key] == "correct":
        verdict_animation(
            "🏆 CASE SOLVED!<br>YOU WIN!",
            st.session_state[attempts_key]
        )

        solution = SOLUTIONS[case["id"]]

        st.markdown("### 🔎 The Investigation Revealed")

        st.markdown(f"**Culprit:** {solution['culprit']}")

        st.markdown("**Motive**")
        st.write(solution["motive"])

        st.markdown("**Method**")
        st.write(solution["method"])

        st.markdown("**How the evidence exposed the culprit**")
        st.write(solution["explanation"])

        st.markdown("**Decisive clues**")
        for clue in solution["clues"]:
            st.write(f"🔹 {clue}")
    st.info("The system does not automatically declare a suspect guilty. The investigator must explain the evidence and uncertainty.")
