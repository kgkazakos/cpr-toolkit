"""Streamlit UI for the CPR Toolkit ecosystem dashboard.

Launch:
    streamlit run -m cpr_toolkit.ui
    # or
    python -m streamlit run cpr_toolkit/ui.py
"""

from __future__ import annotations

import streamlit as st

from cpr_toolkit.engine import doctor, ecosystem_stats, suggest
from cpr_toolkit.models import Audience, MethodType
from cpr_toolkit.registry import SEASONS, TOOLS

# ── Page config ──────────────────────────────────────────────────────────────

st.set_page_config(page_title="CPR Toolkit", page_icon="🔬", layout="wide")

# ── Custom CSS ───────────────────────────────────────────────────────────────

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=DM+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
code, .stCode, pre {
    font-family: 'DM Mono', monospace !important;
}

section[data-testid="stSidebar"] {
    background-color: #1a1a1a;
    color: #e0e0e0;
}
section[data-testid="stSidebar"] * {
    color: #e0e0e0 !important;
}
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stRadio label,
section[data-testid="stSidebar"] .stTextInput label {
    color: #aaa !important;
    font-size: 0.85rem;
}

.main .block-container {
    background-color: #fbfaf8;
    padding-top: 2rem;
}

div.stTabs [data-baseweb="tab-list"] {
    gap: 0.5rem;
}
div.stTabs [data-baseweb="tab"] {
    font-family: 'DM Mono', monospace;
    font-size: 0.85rem;
}

.tool-card {
    border: 1px solid #e5e5e5;
    border-left: 3px solid #854F0B;
    border-radius: 8px;
    padding: 14px 16px;
    margin-bottom: 10px;
    background: #fff;
}
.tool-card h4 {
    font-family: 'DM Mono', monospace;
    font-size: 0.95rem;
    margin: 0 0 4px 0;
    color: #222;
}
.tool-card p {
    font-size: 0.85rem;
    color: #555;
    margin: 0 0 8px 0;
}
.chip {
    display: inline-block;
    padding: 1px 8px;
    border-radius: 4px;
    font-size: 0.75rem;
    margin-right: 4px;
    margin-bottom: 4px;
}
.chip-method-q { background: #e6f1fb; color: #185fa5; }
.chip-method-n { background: #faeeda; color: #854f0b; }
.chip-method-m { background: #f1efe8; color: #5f5e5a; }
.chip-stack { background: #f5f5f5; color: #888; }
.chip-aud-p { background: #e1f5ee; color: #0f6e56; }
.chip-aud-ai { background: #e6f1fb; color: #185fa5; }
.chip-aud-ac { background: #faeeda; color: #854f0b; }
.chip-aud-ld { background: #faece7; color: #993c1d; }

.season-header {
    font-family: 'DM Mono', monospace;
    font-size: 0.8rem;
    color: #888;
    padding: 8px 0 4px;
    border-top: 1px solid #e5e5e5;
    margin-top: 16px;
}

.stat-box {
    text-align: center;
    padding: 20px 10px;
    border-radius: 8px;
    background: #fff;
    border: 1px solid #e5e5e5;
}
.stat-box .num {
    font-family: 'DM Mono', monospace;
    font-size: 2rem;
    font-weight: 700;
    color: #d94f2a;
}
.stat-box .lbl {
    font-size: 0.8rem;
    color: #888;
    margin-top: 4px;
}

.credit {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    color: #aaa;
    text-align: center;
    padding: 24px 0 8px;
}
</style>
""",
    unsafe_allow_html=True,
)

# ── Sidebar ──────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("### 🔬 CPR Toolkit")
    st.markdown(
        "<span style='font-size:0.8rem; color:#888;'>"
        "Meta-package for the CPR Orbital ecosystem<br>"
        "40 tools · 6 seasons · Mar – May 2026"
        "</span>",
        unsafe_allow_html=True,
    )
    st.markdown("---")

    season_filter = st.selectbox(
        "Season",
        ["All"] + [f"S{s.number} — {s.name}" for s in SEASONS],
    )
    method_filter = st.selectbox(
        "Method",
        ["All", "Qualitative", "Quantitative", "Mixed"],
    )
    audience_filter = st.selectbox(
        "Audience",
        ["All", "Practitioners", "AI / ML", "Academic", "Leadership"],
    )

    st.markdown("---")
    st.markdown(
        "<span style='font-size:0.7rem; color:#666;'>"
        "CPR Orbital · kgkazakos.github.io"
        "</span>",
        unsafe_allow_html=True,
    )

# ── Filter logic ─────────────────────────────────────────────────────────────

filtered = list(TOOLS)

if season_filter != "All":
    sn = int(season_filter.split("S")[1][0])
    filtered = [t for t in filtered if t.season == sn]

if method_filter != "All":
    mval = {"Qualitative": MethodType.QUALITATIVE, "Quantitative": MethodType.QUANTITATIVE, "Mixed": MethodType.MIXED}[method_filter]
    filtered = [t for t in filtered if t.method == mval]

if audience_filter != "All":
    aval = {"Practitioners": Audience.PRACTITIONERS, "AI / ML": Audience.AI_ML, "Academic": Audience.ACADEMIC, "Leadership": Audience.LEADERSHIP}[audience_filter]
    filtered = [t for t in filtered if aval in t.audiences]

# ── Tabs ─────────────────────────────────────────────────────────────────────

tab_browse, tab_suggest, tab_doctor, tab_stats = st.tabs(
    ["Browse", "Suggest", "Doctor", "Stats"]
)

# ── Browse tab ───────────────────────────────────────────────────────────────

SEASON_COLORS = {s.number: s.color for s in SEASONS}
METHOD_CHIP = {MethodType.QUALITATIVE: "chip-method-q", MethodType.QUANTITATIVE: "chip-method-n", MethodType.MIXED: "chip-method-m"}
AUD_CHIP = {Audience.PRACTITIONERS: "chip-aud-p", Audience.AI_ML: "chip-aud-ai", Audience.ACADEMIC: "chip-aud-ac", Audience.LEADERSHIP: "chip-aud-ld"}


def _render_tool_card(tool, color: str) -> str:
    chips = f'<span class="chip {METHOD_CHIP[tool.method]}">{tool.method.short}</span>'
    for s in tool.stack:
        chips += f' <span class="chip chip-stack">{s}</span>'
    for a in tool.audiences:
        chips += f' <span class="chip {AUD_CHIP[a]}">{a.value}</span>'

    return (
        f'<div class="tool-card" style="border-left-color:{color}">'
        f'<h4>#{tool.number} {tool.name}</h4>'
        f'<p>{tool.description}</p>'
        f'<div>{chips}</div>'
        f'</div>'
    )


with tab_browse:
    st.markdown(f"**{len(filtered)}** of {len(TOOLS)} tools shown")

    current_s = -1
    col1, col2 = st.columns(2)
    idx = 0
    for tool in filtered:
        if tool.season != current_s:
            current_s = tool.season
            sn = next((s for s in SEASONS if s.number == current_s), None)
            label = f"S{current_s} — {sn.name}" if sn else f"S{current_s}"
            st.markdown(f'<div class="season-header">{label}</div>', unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            idx = 0

        color = SEASON_COLORS.get(tool.season, "#888")
        target = col1 if idx % 2 == 0 else col2
        with target:
            st.markdown(_render_tool_card(tool, color), unsafe_allow_html=True)
        idx += 1

# ── Suggest tab ──────────────────────────────────────────────────────────────

with tab_suggest:
    st.markdown("**Describe your research task** and get tool recommendations.")
    task_input = st.text_area(
        "What are you trying to do?",
        placeholder="e.g. I need to clean survey data and find behavioural segments",
        height=80,
    )
    use_llm = st.checkbox("Use LLM enrichment", value=False)

    if st.button("Suggest tools", type="primary") and task_input.strip():
        if use_llm:
            from cpr_toolkit.llm_enrich import llm_available, llm_suggest
            if llm_available():
                results = llm_suggest(task_input)
            else:
                st.info("No LLM API key detected — using rule-based matching.")
                results = suggest(task_input)
        else:
            results = suggest(task_input)

        if results:
            for r in results:
                color = SEASON_COLORS.get(r.tool.season, "#888")
                pct = int(r.score * 100)
                st.markdown(
                    f'<div class="tool-card" style="border-left-color:{color}">'
                    f'<h4>{r.tool.name}  <span style="color:#d94f2a; font-size:0.8rem;">{pct}% match</span></h4>'
                    f'<p>{r.tool.description}</p>'
                    f'<p style="font-size:0.8rem; color:#888;">{r.rationale}</p>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
        else:
            st.warning("No matching tools found.  Try rephrasing your task.")

# ── Doctor tab ───────────────────────────────────────────────────────────────

with tab_doctor:
    st.markdown("**Installation health check** — which tools are importable in this environment.")
    if st.button("Run doctor check", type="primary"):
        results = doctor()
        installed = sum(1 for r in results if r.installed)
        total = len(results)
        pct = int(installed / total * 100) if total else 0
        st.progress(pct / 100, text=f"{installed}/{total} tools installed ({pct}%)")

        for r in results:
            icon = "✅" if r.installed else "❌"
            ver = f"v{r.version}" if r.version else ""
            st.text(f"  {icon}  {r.tool.name:<28s}  {ver}")

# ── Stats tab ────────────────────────────────────────────────────────────────

with tab_stats:
    s = ecosystem_stats()

    c1, c2, c3, c4 = st.columns(4)
    for col, num, lbl in [
        (c1, s["total"], "Total tools"),
        (c2, s["publishable"], "Publishable"),
        (c3, s["seasons"], "Seasons"),
        (c4, len(s["by_stack"]), "Stack components"),
    ]:
        with col:
            st.markdown(
                f'<div class="stat-box">'
                f'<div class="num">{num}</div>'
                f'<div class="lbl">{lbl}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

    st.markdown("#### By method")
    for m, c in s["by_method"].items():
        st.text(f"  {m:<12s}  {'█' * c} {c}")

    st.markdown("#### By season")
    for label, c in s["by_season"].items():
        st.text(f"  {label:<12s}  {'█' * c} {c}")

# ── Footer ───────────────────────────────────────────────────────────────────

st.markdown(
    '<div class="credit">CPR Toolkit · Meta-package for the CPR Orbital ecosystem · kgkazakos.github.io</div>',
    unsafe_allow_html=True,
)
