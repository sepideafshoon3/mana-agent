from __future__ import annotations

from pathlib import Path

import streamlit as st

from mana_agent.ui.streamlit_helpers import (
    find_mana_root,
    get_index_stats,
    get_last_analysis_summary,
    get_metrics_summary,
)


def render(root: Path | None = None) -> None:
    root = root or find_mana_root()
    st.header("Project Overview")
    st.caption(f"Repository root: `{root}`")

    m = get_metrics_summary(root)
    idx = get_index_stats(root)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Index Ready", "✅" if idx.get("ready") else "❌", idx.get("chunks", 0))
    c2.metric("Sessions / Traces", m.get("sessions", 0))
    c3.metric("Success Rate", f"{m.get('success_rate', 0)}%")
    c4.metric("Tokens", m.get("total_tokens", 0))

    st.subheader("Last Analysis")
    analysis = get_last_analysis_summary(root)
    if analysis.get("type") == "md":
        st.markdown(analysis.get("preview", "")[:1500])
        st.caption(f"Source: {analysis.get('path')}")
    elif analysis.get("type") == "json":
        st.json(analysis.get("data", {}))
    else:
        st.info(analysis.get("message", "No analysis yet. Open Analyze to start one."))

    st.subheader("Quick links")
    st.markdown(
        "- **Chat** — multi-conversation chat with live execution events\n"
        "- **Analyze** — start repository analysis and inspect artifacts\n"
        "- **Taskboard & Traces** — multi-agent task state\n"
        "- **Observability** — redacted span explorer"
    )
# from __future__ import annotations

# from pathlib import Path

# import streamlit as st

# from mana_agent.ui.streamlit_helpers import (
#     find_mana_root,
#     get_index_stats,
#     get_last_analysis_summary,
#     get_metrics_summary,
# )


# def _inject_overview_theme() -> None:
#     """Scoped, presentation-only styling for this page. No logic here."""
#     st.markdown(
#         """
#         <style>
#         :root{
#           --mana-bg:#0a0e1a;--mana-panel:#0d1326;--mana-border:rgba(255,255,255,.08);
#           --mana-text:#e5e9f5;--mana-muted:#8b93a7;
#           --mana-blue:#3b82f6;--mana-cyan:#22d3ee;--mana-purple:#8b5cf6;--mana-teal:#2dd4bf;
#         }
#         .stApp{
#           background:
#             radial-gradient(circle at 10% 0%, rgba(59,130,246,.06), transparent 35%),
#             radial-gradient(circle at 90% 10%, rgba(139,92,246,.06), transparent 35%),
#             var(--mana-bg);
#         }
#         section[data-testid="stSidebar"]{
#           background:#0b1120;border-right:1px solid var(--mana-border);
#         }
#         h1{
#           background:linear-gradient(135deg,#a78bfa,#818cf8,#38bdf8);
#           -webkit-background-clip:text;background-clip:text;color:transparent;
#           filter:drop-shadow(0 0 18px rgba(99,102,241,.25));
#         }
#         h2, h3{color:var(--mana-text)}
#         [data-testid="stCaptionContainer"]{color:var(--mana-muted) !important}
#         [data-testid="stMetric"]{
#           background:var(--mana-panel);border:1px solid var(--mana-border);
#           border-radius:12px;padding:10px 14px;
#         }
#         [data-testid="stMetricValue"]{
#           background:linear-gradient(135deg,var(--mana-blue),var(--mana-cyan));
#           -webkit-background-clip:text;background-clip:text;color:transparent;
#         }
#         [data-testid="stMetricLabel"]{color:var(--mana-muted)}
#         div[data-testid="stExpander"]{
#           background:var(--mana-panel);border:1px solid var(--mana-border);border-radius:12px;
#         }
#         div[data-testid="stAlert"]{
#           background:var(--mana-panel);border:1px solid var(--mana-border);border-radius:12px;
#         }
#         div[data-testid="stJson"]{
#           background:var(--mana-panel) !important;border:1px solid var(--mana-border);
#           border-radius:12px;
#         }
#         code, .stMarkdown code{color:#5eead4;background:#0f1830}
#         .stMarkdown ul li::marker{color:var(--mana-teal)}
#         </style>
#         """,
#         unsafe_allow_html=True,
#     )


# def render(root: Path | None = None) -> None:
#     root = root or find_mana_root()
#     _inject_overview_theme()
#     st.header("Project Overview")
#     st.caption(f"Repository root: `{root}`")

#     m = get_metrics_summary(root)
#     idx = get_index_stats(root)
#     c1, c2, c3, c4 = st.columns(4)
#     c1.metric("Index Ready", "✅" if idx.get("ready") else "❌", idx.get("chunks", 0))
#     c2.metric("Sessions / Traces", m.get("sessions", 0))
#     c3.metric("Success Rate", f"{m.get('success_rate', 0)}%")
#     c4.metric("Tokens", m.get("total_tokens", 0))

#     st.subheader("Last Analysis")
#     analysis = get_last_analysis_summary(root)
#     if analysis.get("type") == "md":
#         st.markdown(analysis.get("preview", "")[:1500])
#         st.caption(f"Source: {analysis.get('path')}")
#     elif analysis.get("type") == "json":
#         st.json(analysis.get("data", {}))
#     else:
#         st.info(analysis.get("message", "No analysis yet. Open Analyze to start one."))

#     st.subheader("Quick links")
#     st.markdown(
#         "- **Chat** — multi-conversation chat with live execution events\n"
#         "- **Analyze** — start repository analysis and inspect artifacts\n"
#         "- **Taskboard & Traces** — multi-agent task state\n"
#         "- **Observability** — redacted span explorer"
#     )