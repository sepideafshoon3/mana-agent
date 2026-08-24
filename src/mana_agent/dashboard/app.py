"""Mana-Agent Streamlit dashboard entrypoint.

Uses Streamlit multipage navigation (`st.navigation` / `st.Page`) so sidebar
items are real app routes with active state — not checkbox/radio forms.

Launch:
  mana-agent dashboard
  streamlit run src/mana_agent/dashboard/app.py
"""

from __future__ import annotations

import os
import sys

try:
    import streamlit as st
except ImportError as exc:  # pragma: no cover
    print(
        "ERROR: streamlit is required. pip install 'mana-agent[dashboard]'",
        file=sys.stderr,
    )
    raise SystemExit(1) from exc

from mana_agent.dashboard.views import (
    analyze,
    automations,
    chat,
    canvas,
    computer_control,
    connectors,
    fleet,
    inbox,
    metrics,
    memory_capsules,
    observability,
    overview,
    processes,
    reports,
    skills,
    taskboard,
)
from mana_agent.ui.streamlit_helpers import find_mana_root

st.set_page_config(
    page_title="Mana Agent",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)


def _inject_global_theme(dark: bool = True) -> None:
    """Presentation-only styling shared by every page.

    This runs on every rerun (Streamlit re-executes app.py on each page
    navigation), so this is the single place that styles the whole app —
    individual pages no longer need their own copy of this block.
    """
    if dark:
        bg = "#0a0e1a"
        panel = "#0d1326"
        sidebar_bg = "#0b1120"
        border = "rgba(255,255,255,.08)"
        text = "#e5e9f5"
        muted = "#8b93a7"
        code_bg = "#0f1830"
        h1_glow = "filter:drop-shadow(0 0 18px rgba(99,102,241,.25));"
        header_border = "rgba(255,255,255,.06)"
    else:
        bg = "#f4f6fb"
        panel = "#ffffff"
        sidebar_bg = "#eef1fa"
        border = "rgba(15,23,42,.10)"
        text = "#0f172a"
        muted = "#5b6478"
        code_bg = "#eef2ff"
        h1_glow = ""
        header_border = "rgba(15,23,42,.08)"

    st.markdown(
        f"""
        <style>
        :root{{
          --mana-bg:{bg};--mana-panel:{panel};--mana-border:{border};
          --mana-text:{text};--mana-muted:{muted};
          --mana-blue:#3b82f6;--mana-cyan:#22d3ee;--mana-purple:#8b5cf6;--mana-teal:#2dd4bf;
        }}
        .stApp{{
          background:
            radial-gradient(circle at 10% 0%, rgba(59,130,246,.06), transparent 35%),
            radial-gradient(circle at 90% 10%, rgba(139,92,246,.06), transparent 35%),
            var(--mana-bg);
        }}

        /* Streamlit's own top header/toolbar is a separate fixed element,
           not covered by .stApp — style it explicitly or it stays white. */
        header[data-testid="stHeader"]{{
          background:var(--mana-bg) !important;
          border-bottom:1px solid {header_border};
        }}
        [data-testid="stDecoration"]{{
          background:linear-gradient(90deg,var(--mana-blue),var(--mana-purple),var(--mana-cyan)) !important;
        }}
        header[data-testid="stHeader"] svg,
        header[data-testid="stHeader"] button,
        header[data-testid="stHeader"] span,
        header[data-testid="stHeader"] p{{
          color:var(--mana-text) !important;fill:var(--mana-text) !important;
        }}
        header[data-testid="stHeader"] button:hover{{
          background:rgba(59,130,246,.12) !important;
        }}

        /* Sidebar shell */
        section[data-testid="stSidebar"]{{
          background:{sidebar_bg};border-right:1px solid var(--mana-border);
        }}
        section[data-testid="stSidebar"] h2{{
          background:linear-gradient(135deg,#a78bfa,#818cf8,#38bdf8);
          -webkit-background-clip:text;background-clip:text;color:transparent;
          font-weight:800;
        }}
        section[data-testid="stSidebar"] [data-testid="stCaptionContainer"]{{
          color:var(--mana-muted) !important;
        }}

        /* Multipage nav: section labels + links + active state */
        [data-testid="stSidebarNavSectionHeader"]{{
          color:var(--mana-muted) !important;letter-spacing:.06em;
          font-size:11px;text-transform:uppercase;
        }}
        [data-testid="stSidebarNav"] a,
        [data-testid="stSidebarNavLink"]{{
          border-radius:10px;color:var(--mana-text) !important;
          transition:background .15s ease,color .15s ease;
        }}
        [data-testid="stSidebarNav"] a:hover,
        [data-testid="stSidebarNavLink"]:hover{{
          background:rgba(59,130,246,.12) !important;
        }}
        [data-testid="stSidebarNav"] a[aria-current="page"],
        [data-testid="stSidebarNavLink"][aria-current="page"]{{
          background:linear-gradient(135deg, rgba(59,130,246,.28), rgba(139,92,246,.18)) !important;
          border:1px solid rgba(255,255,255,.10);
          color:#f2f5fc !important;
          box-shadow:0 0 0 1px rgba(59,130,246,.15) inset;
        }}

        /* Shared sidebar controls */
        section[data-testid="stSidebar"] .stTextInput input{{
          background:var(--mana-panel) !important;color:var(--mana-text) !important;
          border:1px solid var(--mana-border) !important;border-radius:10px !important;
        }}
        section[data-testid="stSidebar"] .stTextInput input:focus{{
          border-color:var(--mana-teal) !important;
          box-shadow:0 0 0 1px var(--mana-teal) !important;
        }}

        /* Common page elements, applied globally so pages don't repeat this */
        h1{{
          background:linear-gradient(135deg,#a78bfa,#818cf8,#38bdf8);
          -webkit-background-clip:text;background-clip:text;color:transparent;
          {h1_glow}
        }}
        h2, h3{{color:var(--mana-text)}}
        [data-testid="stCaptionContainer"]{{color:var(--mana-muted) !important}}
        .stButton>button{{
          background:linear-gradient(135deg,var(--mana-blue),var(--mana-cyan));
          color:#04121a;border:0;border-radius:10px;font-weight:700;
          box-shadow:0 4px 16px rgba(34,211,238,.25);
        }}
        .stButton>button:hover{{filter:brightness(1.06)}}
        .stButton>button:disabled{{
          background:rgba(128,128,128,.15);color:var(--mana-muted);box-shadow:none;
        }}
        div[data-baseweb="select"]>div, .stTextInput input{{
          background:var(--mana-panel) !important;color:var(--mana-text) !important;
          border:1px solid var(--mana-border) !important;border-radius:10px !important;
        }}
        div[data-baseweb="select"]>div:focus-within{{
          border-color:var(--mana-teal) !important;
          box-shadow:0 0 0 1px var(--mana-teal) !important;
        }}
        [data-testid="stMetric"]{{
          background:var(--mana-panel);border:1px solid var(--mana-border);
          border-radius:12px;padding:10px 14px;
        }}
        [data-testid="stMetricValue"]{{
          background:linear-gradient(135deg,var(--mana-blue),var(--mana-cyan));
          -webkit-background-clip:text;background-clip:text;color:transparent;
        }}
        [data-testid="stMetricLabel"]{{color:var(--mana-muted)}}
        div[data-testid="stExpander"]{{
          background:var(--mana-panel);border:1px solid var(--mana-border);border-radius:12px;
        }}
        div[data-testid="stAlert"]{{
          background:var(--mana-panel);border:1px solid var(--mana-border);border-radius:12px;
        }}
        div[data-testid="stJson"]{{
          background:var(--mana-panel) !important;border:1px solid var(--mana-border);
          border-radius:12px;
        }}
        code, .stMarkdown code{{color:#0d9488;background:{code_bg}}}
        .stMarkdown ul li::marker{{color:var(--mana-teal)}}
        </style>
        """,
        unsafe_allow_html=True,
    )


st.session_state.setdefault("mana_dark_mode", True)
_inject_global_theme(dark=st.session_state["mana_dark_mode"])

root = find_mana_root()
st.session_state.setdefault("mana_dashboard_root", str(root))
st.session_state.setdefault(
    "mana_api_base", str(os.getenv("MANA_DASHBOARD_API_BASE") or "")
)


def _page(fn, *, title: str, icon: str, url_path: str, default: bool = False):
    def _runner() -> None:
        fn(root)

    return st.Page(_runner, title=title, icon=icon, url_path=url_path, default=default)


def _render_shared_sidebar() -> None:
    """Render controls whose state must survive Streamlit page navigation."""
    st.sidebar.markdown("## 🧠 Mana Agent")
    st.sidebar.caption(f"Root: `{root.name}`")
    st.sidebar.toggle("🌙 Dark mode", key="mana_dark_mode")
    st.sidebar.text_input("Live API base", key="mana_api_base")
    st.sidebar.caption(
        "Navigation uses Streamlit page routes with active highlighting."
    )


pages = {
    "Workspace": [
        _page(
            overview.render,
            title="Overview",
            icon="🏠",
            url_path="overview",
            default=True,
        ),
        _page(chat.render, title="Chat", icon="💬", url_path="chat"),
        _page(canvas.render, title="Live Canvas", icon="🖼️", url_path="canvas"),
        _page(analyze.render, title="Analyze", icon="🔬", url_path="analyze"),
        _page(reports.render, title="Reports", icon="📄", url_path="reports"),
        _page(
            skills.render, title="Skill Workshop", icon="🧩", url_path="skill-workshop"
        ),
    ],
    "Runtime": [
        _page(inbox.render, title="Human Inbox", icon="📥", url_path="inbox"),
        _page(
            taskboard.render, title="Taskboard & Traces", icon="🗂️", url_path="taskboard"
        ),
        _page(
            observability.render,
            title="Observability",
            icon="📡",
            url_path="observability",
        ),
        _page(metrics.render, title="Metrics", icon="📊", url_path="metrics"),
        _page(
            memory_capsules.render,
            title="Memory Capsules",
            icon="🧠",
            url_path="memory-capsules",
        ),
        _page(processes.render, title="Processes", icon="⚙️", url_path="processes"),
    ],
    "Operations": [
        _page(fleet.render, title="Fleet", icon="🛰️", url_path="fleet"),
        _page(
            computer_control.render,
            title="Computer Control",
            icon="🖥️",
            url_path="computer-control",
        ),
        _page(connectors.render, title="Connectors", icon="🔌", url_path="connectors"),
        _page(
            automations.render, title="Automations", icon="⚡", url_path="automations"
        ),
    ],
}

nav = st.navigation(pages, position="sidebar")
_render_shared_sidebar()
nav.run()