"""Core engine — doctor checks, rule-based suggest, and ecosystem statistics."""

from __future__ import annotations

import importlib
import re
from collections import Counter
from typing import Any, Dict, List, Optional

from cpr_toolkit.models import (
    DoctorResult,
    MethodType,
    OrbitalTool,
    SuggestResult,
)
from cpr_toolkit.registry import SEASONS, TOOLS, publishable_tools, tools_in_season

# ── Doctor ───────────────────────────────────────────────────────────────────


def _try_import(import_name: str) -> tuple[bool, Optional[str], Optional[str]]:
    """Attempt to import a module and return (ok, version, error)."""
    try:
        mod = importlib.import_module(import_name)
        version = getattr(mod, "__version__", None)
        return True, version, None
    except ImportError as exc:
        return False, None, str(exc)
    except Exception as exc:  # noqa: BLE001
        return False, None, f"Unexpected error: {exc}"


def doctor(
    tools: Optional[List[OrbitalTool]] = None,
) -> List[DoctorResult]:
    """Check importability and version for each tool.

    Parameters
    ----------
    tools:
        Subset of tools to check.  Defaults to all PUBLISH-status tools.

    Returns
    -------
    List of DoctorResult records, one per tool.
    """
    if tools is None:
        tools = publishable_tools()

    results: List[DoctorResult] = []
    for tool in tools:
        ok, version, error = _try_import(tool.import_name)
        results.append(DoctorResult(tool=tool, installed=ok, version=version, error=error))
    return results


# ── Suggest (rule-based) ─────────────────────────────────────────────────────

# Keyword → tool name mapping for targeted matches
_KEYWORD_MAP: Dict[str, List[str]] = {
    "transcript": ["transcript-cleaner", "divergence-probe", "pii-scrubber"],
    "survey": ["survey-cleaner", "survey-designer", "kano-analyzer", "driver-analysis"],
    "bias": ["bias-audit", "qual-sniffer"],
    "persona": ["persona-forge", "synthetic-participants"],
    "synthetic": ["synthetic-participants", "persona-forge", "synthetic-panel"],
    "interview": ["interview-sim", "guide-scorer", "qual-sniffer"],
    "saturation": ["saturation-meter"],
    "benchmark": ["uxr-bench", "coding-eval"],
    "coding": ["coding-eval"],
    "effect": ["effect-sizer"],
    "sample": ["sample-sizer"],
    "panel": ["synthetic-panel"],
    "trend": ["research-radar"],
    "evidence": ["evidence-chain"],
    "plan": ["study-planner"],
    "nps": ["driver-analysis"],
    "maxdiff": ["max-diff-analyzer"],
    "max-diff": ["max-diff-analyzer"],
    "kano": ["kano-analyzer"],
    "driver": ["driver-analysis"],
    "segment": ["segment-finder"],
    "usability": ["usability-metrics-kit"],
    "sus": ["usability-metrics-kit"],
    "screener": ["screener-generator"],
    "recruit": ["screener-generator"],
    "brief": ["brief-to-questions", "stakeholder-brief-writer"],
    "prd": ["brief-to-questions"],
    "pii": ["pii-scrubber"],
    "privacy": ["pii-scrubber"],
    "affinity": ["affinity-bot"],
    "theme": ["affinity-bot"],
    "jtbd": ["jtbd-extractor"],
    "job": ["jtbd-extractor"],
    "journey": ["journey-map-generator"],
    "impact": ["insight-ledger"],
    "decision": ["insight-ledger"],
    "stakeholder": ["stakeholder-brief-writer"],
    "executive": ["stakeholder-brief-writer"],
    "summary": ["stakeholder-brief-writer"],
    "literature": ["lit-review-assistant"],
    "paper": ["lit-review-assistant"],
    "citation": ["lit-review-assistant"],
    "prompt": ["uxr-prompt-pack"],
    "rubric": ["research-rubric"],
    "guide": ["guide-scorer", "qual-sniffer"],
    "qual": ["qual-sniffer", "quant-qual-bridge"],
    "quant": ["quant-qual-bridge", "driver-analysis"],
    "mixed": ["quant-qual-bridge", "behavioral-profile"],
    "stat": ["stat-narrator", "effect-sizer"],
    "narrative": ["stat-narrator"],
    "compare": ["insight-differ"],
    "contradiction": ["insight-differ", "divergence-probe"],
    "gap": ["divergence-probe", "recall-probe"],
    "longitudinal": ["recall-probe"],
    "profile": ["behavioral-profile"],
    "behaviour": ["behavioral-profile"],
    "behavior": ["behavioral-profile"],
    "radar": ["research-radar"],
    "ops": ["study-planner", "research-radar"],
    "clean": ["transcript-cleaner", "survey-cleaner"],
    "redact": ["pii-scrubber"],
}


def suggest(
    query: str,
    top_k: int = 5,
) -> List[SuggestResult]:
    """Rule-based tool recommendation from a natural-language research task.

    Scoring: keyword hits contribute +0.3 each, description overlap +0.1
    per matching token, method-type alignment +0.15.  Scores are normalised
    to [0, 1].

    Parameters
    ----------
    query:
        Free-text description of a research task.
    top_k:
        Number of recommendations to return.
    """
    q_lower = query.lower()
    q_tokens = set(re.findall(r"[a-z]+", q_lower))

    scores: Dict[str, float] = {}
    rationales: Dict[str, List[str]] = {}
    tool_lookup = {t.name: t for t in TOOLS}

    # Keyword map scoring
    for keyword, tool_names in _KEYWORD_MAP.items():
        if keyword in q_lower:
            for name in tool_names:
                scores[name] = scores.get(name, 0.0) + 0.3
                rationales.setdefault(name, []).append(f"Keyword match: '{keyword}'")

    # Description overlap scoring
    for tool in TOOLS:
        desc_tokens = set(re.findall(r"[a-z]+", tool.description.lower()))
        overlap = q_tokens & desc_tokens
        if overlap:
            bonus = len(overlap) * 0.1
            scores[tool.name] = scores.get(tool.name, 0.0) + bonus
            if len(overlap) >= 2:
                rationales.setdefault(tool.name, []).append(
                    f"Description overlap: {', '.join(sorted(overlap)[:4])}"
                )

    # Method type alignment
    method_signals = {
        MethodType.QUALITATIVE: {"qualitative", "interview", "transcript", "theme", "code"},
        MethodType.QUANTITATIVE: {"quantitative", "survey", "metric", "score", "number", "statistical"},
        MethodType.MIXED: {"mixed", "bridge", "combine", "integrate"},
    }
    for method, keywords in method_signals.items():
        if q_tokens & keywords:
            for tool in TOOLS:
                if tool.method == method:
                    scores[tool.name] = scores.get(tool.name, 0.0) + 0.15

    # Normalise and sort
    if not scores:
        return []

    max_score = max(scores.values()) or 1.0
    results: List[SuggestResult] = []
    for name, raw in sorted(scores.items(), key=lambda x: -x[1])[:top_k]:
        tool = tool_lookup[name]
        reasons = rationales.get(name, ["General relevance via description overlap"])
        results.append(
            SuggestResult(
                tool=tool,
                score=round(raw / max_score, 2),
                rationale="; ".join(reasons[:3]),
            )
        )

    return results


# ── Ecosystem statistics ─────────────────────────────────────────────────────


def ecosystem_stats() -> Dict[str, Any]:
    """Compute aggregate statistics about the orbital ecosystem."""
    method_counts = Counter(t.method.short for t in TOOLS)
    audience_counts: Counter[str] = Counter()
    stack_counts: Counter[str] = Counter()
    season_counts: Dict[str, int] = {}

    for t in TOOLS:
        for a in t.audiences:
            audience_counts[a.value] += 1
        for s in t.stack:
            stack_counts[s] += 1

    for s in SEASONS:
        season_counts[s.label] = len(tools_in_season(s.number))

    pub = len(publishable_tools())
    return {
        "total": len(TOOLS),
        "publishable": pub,
        "seasons": len(SEASONS),
        "by_method": dict(method_counts),
        "by_audience": dict(audience_counts.most_common()),
        "by_stack": dict(stack_counts.most_common()),
        "by_season": season_counts,
    }
