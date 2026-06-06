"""Registry of all CPR Orbital tools.

This module contains the canonical list of every orbital tool, its season,
method type, audiences, stack, and publication status.  The registry is the
single source of truth consumed by the CLI, Streamlit UI, and doctor check.
"""

from __future__ import annotations

from typing import Dict, List, Optional

from cpr_toolkit.models import Audience, MethodType, OrbitalTool, Season, ToolStatus

# ── Seasons ──────────────────────────────────────────────────────────────────

SEASONS: List[Season] = [
    Season(1, "Signal starters", "Mar 20 – Apr 24", "#1D9E75",
           "Foundational tools for cleaning, scoring, and comparing research inputs."),
    Season(2, "Synthetic & simulation", "May 1 – Jun 5", "#7F77DD",
           "Synthetic participants, interview simulation, and persona generation."),
    Season(3, "Evaluation & benchmarks", "Jun 12 – Jul 17", "#BA7517",
           "Bias detection, coding evaluation, and research quality benchmarks."),
    Season(4, "Research ops", "Jul 24 – Aug 28", "#185FA5",
           "Operational tooling for panels, planning, trend-monitoring, and evidence chains."),
    Season(5, "Quant & mixed methods", "Sep 4 – Oct 9", "#D85A30",
           "Quantitative analysis, survey design, segmentation, and mixed-method bridges."),
    Season(6, "Pre-study & impact", "Oct 16 – Dec 18", "#854F0B",
           "Pre-study scaffolding, synthesis, journey mapping, and research-to-impact tracking."),
]

P = Audience.PRACTITIONERS
AI = Audience.AI_ML
AC = Audience.ACADEMIC
LD = Audience.LEADERSHIP
Q = MethodType.QUALITATIVE
N = MethodType.QUANTITATIVE
M = MethodType.MIXED
PUB = ToolStatus.PUBLISH

# ── Tools ────────────────────────────────────────────────────────────────────

TOOLS: List[OrbitalTool] = [
    # ── S1  Signal starters ──────────────────────────────────────────────────
    OrbitalTool(1, "transcript-cleaner",
        "Fixes diarization errors, speaker gaps and messy turn-taking in raw transcripts",
        season=1, method=Q, stack=["CLI"], audiences=[P], status=PUB, week="Mar 20"),
    OrbitalTool(2, "uxr-prompt-pack",
        "Versioned LLM prompt library for UX research tasks, with built-in output evals",
        season=1, method=Q, stack=["CLI", "Evals"], audiences=[P, AI], status=PUB, week="Mar 27"),
    OrbitalTool(3, "qual-sniffer",
        "Detects methodological weaknesses in discussion guides and research plans",
        season=1, method=Q, stack=["CLI"], audiences=[P], status=PUB, week="Apr 3"),
    OrbitalTool(4, "survey-cleaner",
        "Removes speeders, straight-liners and gibberish open-ends from raw survey exports",
        season=1, method=N, stack=["CLI"], audiences=[P, AI], status=PUB, week="Apr 10"),
    OrbitalTool(5, "insight-differ",
        "Compares two research reports and surfaces contradictions, overlaps, and gaps",
        season=1, method=Q, stack=["Streamlit"], audiences=[P, LD], status=PUB, week="Apr 17"),
    OrbitalTool(6, "research-rubric",
        "Evaluates qualitative research quality across saturation, bias, and evidence dimensions",
        season=1, method=Q, stack=["DSPy", "Evals"], audiences=[AC, P], status=PUB, week="Apr 24"),

    # ── S2  Synthetic & simulation ───────────────────────────────────────────
    OrbitalTool(7, "guide-scorer",
        "Scores a discussion guide across eight research quality dimensions with rationale",
        season=2, method=Q, stack=["DSPy"], audiences=[P], status=PUB, week="May 1"),
    OrbitalTool(8, "saturation-meter",
        "Estimates thematic saturation from coded transcript data — stop-point guidance",
        season=2, method=Q, stack=["DSPy"], audiences=[AC], status=PUB, week="May 8"),
    OrbitalTool(9, "synthetic-participants",
        "Generates richly profiled synthetic UX research participants with behavioural depth",
        season=2, method=Q, stack=["LangChain"], audiences=[P, AI, AC], status=PUB, week="May 15"),
    OrbitalTool(10, "persona-forge",
        "Controlled persona generation with cross-session behavioural consistency validation",
        season=2, method=Q, stack=["DSPy"], audiences=[AI, P], status=PUB, week="May 22"),
    OrbitalTool(11, "interview-sim",
        "Simulates full user interview sessions — participant roleplay, transcript, auto-codes",
        season=2, method=Q, stack=["LangChain", "Streamlit"], audiences=[P], status=PUB, week="May 29"),
    OrbitalTool(12, "stat-narrator",
        "Translates statistical model outputs into plain-language research narratives",
        season=2, method=N, stack=["DSPy"], audiences=[P, LD], status=PUB, week="Jun 5"),

    # ── S3  Evaluation & benchmarks ──────────────────────────────────────────
    OrbitalTool(13, "divergence-probe",
        "Lightweight Say-Do Gap detection — no graph database required, runs on any transcript",
        season=3, method=Q, stack=["CLI"], audiences=[P, AI, AC, LD], status=PUB, week="Jun 12"),
    OrbitalTool(14, "bias-audit",
        "Detects and categorises interviewer bias patterns across transcript corpora",
        season=3, method=Q, stack=["DSPy"], audiences=[AC, P], status=PUB, week="Jun 19"),
    OrbitalTool(15, "uxr-bench",
        "Benchmark dataset for evaluating LLM performance on qualitative research tasks",
        season=3, method=Q, stack=["Evals"], audiences=[AC, AI], status=PUB, week="Jun 26"),
    OrbitalTool(16, "effect-sizer",
        "Calculates and contextualises effect sizes for research findings with plain-language rationale",
        season=3, method=N, stack=["CLI"], audiences=[AC, P], status=PUB, week="Jul 3"),
    OrbitalTool(17, "recall-probe",
        "Detects say-do inconsistencies across longitudinal study waves over time",
        season=3, method=Q, stack=["LangChain"], audiences=[AC, AI], status=PUB, week="Jul 10"),
    OrbitalTool(18, "coding-eval",
        "Measures LLM thematic coding accuracy and agreement rates against human coders",
        season=3, method=Q, stack=["Evals"], audiences=[AC], status=PUB, week="Jul 17"),

    # ── S4  Research ops ─────────────────────────────────────────────────────
    OrbitalTool(19, "behavioral-profile",
        "Models participant behavioural tendencies and contradictions from prior research data",
        season=4, method=M, stack=["DSPy"], audiences=[AI, AC], status=PUB, week="Jul 24"),
    OrbitalTool(20, "synthetic-panel",
        "Manages a persistent, versioned panel of synthetic research participants",
        season=4, method=Q, stack=["Streamlit"], audiences=[LD, P], status=PUB, week="Jul 31"),
    OrbitalTool(21, "sample-sizer",
        "AI-assisted sample size calculator with method-aware rationale and power analysis",
        season=4, method=N, stack=["CLI", "Streamlit"], audiences=[P, AC], status=PUB, week="Aug 7"),
    OrbitalTool(22, "research-radar",
        "Automated trend monitor delivering weekly domain-specific signals to product researchers",
        season=4, method=M, stack=["LangChain", "Streamlit"], audiences=[P, LD], status=PUB, week="Aug 14"),
    OrbitalTool(23, "evidence-chain",
        "Tracks claim-to-evidence provenance chains through layered research reports",
        season=4, method=Q, stack=["LangChain"], audiences=[AC, LD], status=PUB, week="Aug 21"),
    OrbitalTool(24, "study-planner",
        "AI-assisted research study scoping, timeline generation, and resource estimation",
        season=4, method=M, stack=["Streamlit"], audiences=[P, LD], status=PUB, week="Aug 28"),

    # ── S5  Quant & mixed methods ────────────────────────────────────────────
    OrbitalTool(25, "max-diff-analyzer",
        "LLM-assisted MaxDiff preference analysis — scoring, segmentation, and narrative output",
        season=5, method=N, stack=["DSPy", "Streamlit"], audiences=[P, AC], status=PUB, week="Sep 4"),
    OrbitalTool(26, "kano-analyzer",
        "Classifies features by Kano categories with LLM-assisted survey analysis and visualisation",
        season=5, method=N, stack=["DSPy", "Streamlit"], audiences=[P, AC], status=PUB, week="Sep 11"),
    OrbitalTool(27, "driver-analysis",
        "Identifies key drivers of satisfaction and outcomes from survey and behavioural data",
        season=5, method=N, stack=["CLI", "Streamlit"], audiences=[P, AC], status=PUB, week="Sep 18"),
    OrbitalTool(28, "survey-designer",
        "AI-assisted survey question generation with bias detection and response scale validation",
        season=5, method=N, stack=["DSPy", "Streamlit"], audiences=[P, AI], status=PUB, week="Sep 25"),
    OrbitalTool(29, "quant-qual-bridge",
        "Links quantitative segments to qualitative insight threads across a mixed-methods corpus",
        season=5, method=M, stack=["LangChain"], audiences=[AC, P], status=PUB, week="Oct 2"),
    OrbitalTool(30, "segment-finder",
        "Automated behavioural segmentation from usage and survey data with LLM-generated profiles",
        season=5, method=N, stack=["DSPy", "Streamlit"], audiences=[AI, P], status=PUB, week="Oct 9"),
    OrbitalTool(31, "usability-metrics-kit",
        "Calculates, benchmarks, and narrates SUS, UMUX, SUPR-Q and related usability scores",
        season=5, method=N, stack=["CLI", "Streamlit"], audiences=[P, AC], status=PUB, week="Oct 16"),

    # ── S6  Pre-study & impact ───────────────────────────────────────────────
    OrbitalTool(32, "brief-to-questions",
        "Converts a PM brief or PRD into crisp, answerable, methodologically sound research questions",
        season=6, method=Q, stack=["DSPy"], audiences=[P, LD], status=PUB, week="Oct 23"),
    OrbitalTool(33, "screener-generator",
        "Generates recruitment screeners with quota logic and disqualification criteria from a brief",
        season=6, method=Q, stack=["DSPy", "Streamlit"], audiences=[P], status=PUB, week="Oct 30"),
    OrbitalTool(34, "pii-scrubber",
        "De-identifies transcripts and research data — PII detection and redaction as a risk-reduction measure",
        season=6, method=Q, stack=["CLI"], audiences=[P, AC], status=PUB, week="Nov 6"),
    OrbitalTool(35, "affinity-bot",
        "LLM-powered affinity diagramming and theme clustering directly from raw research notes",
        season=6, method=Q, stack=["Streamlit"], audiences=[P], status=PUB, week="Nov 13"),
    OrbitalTool(36, "jtbd-extractor",
        "Pulls Jobs-to-Be-Done statements and underlying motivations from interview transcripts",
        season=6, method=Q, stack=["DSPy", "Streamlit"], audiences=[P, LD], status=PUB, week="Nov 20"),
    OrbitalTool(37, "journey-map-generator",
        "Scaffolds a journey map with phases, pain points, and emotions from coded research data",
        season=6, method=M, stack=["LangChain", "Streamlit"], audiences=[P, LD], status=PUB, week="Nov 27"),
    OrbitalTool(38, "insight-ledger",
        "Logs which insights influenced product decisions — closes the research-to-impact loop",
        season=6, method=M, stack=["Streamlit"], audiences=[LD, AC], status=PUB, week="Dec 4"),
    OrbitalTool(39, "stakeholder-brief-writer",
        "Auto-generates a one-page executive summary from a full research report",
        season=6, method=Q, stack=["DSPy"], audiences=[LD, P], status=PUB, week="Dec 11"),
    OrbitalTool(40, "lit-review-assistant",
        "Summarises relevant HCI and AI papers for a given research topic with citation scaffolding",
        season=6, method=Q, stack=["LangChain"], audiences=[AC, AI], status=PUB, week="Dec 18"),
]


# ── Lookup helpers ───────────────────────────────────────────────────────────

_BY_NAME: Dict[str, OrbitalTool] = {t.name: t for t in TOOLS}
_BY_NUMBER: Dict[int, OrbitalTool] = {t.number: t for t in TOOLS}
_SEASONS: Dict[int, Season] = {s.number: s for s in SEASONS}


def get_tool(name: str) -> Optional[OrbitalTool]:
    """Return a tool by exact name, or None."""
    return _BY_NAME.get(name)


def get_tool_by_number(number: int) -> Optional[OrbitalTool]:
    """Return a tool by its sequential number, or None."""
    return _BY_NUMBER.get(number)


def get_season(number: int) -> Optional[Season]:
    """Return a season by number, or None."""
    return _SEASONS.get(number)


def tools_in_season(season: int) -> List[OrbitalTool]:
    """Return all tools belonging to a season."""
    return [t for t in TOOLS if t.season == season]


def publishable_tools() -> List[OrbitalTool]:
    """Return all tools with PUBLISH status — the installable set."""
    return [t for t in TOOLS if t.status == ToolStatus.PUBLISH]


def search_tools(query: str) -> List[OrbitalTool]:
    """Simple keyword search across tool names and descriptions."""
    q = query.lower()
    tokens = q.split()
    results: List[OrbitalTool] = []
    for t in TOOLS:
        text = f"{t.name} {t.description}".lower()
        if all(tok in text for tok in tokens):
            results.append(t)
    return results
