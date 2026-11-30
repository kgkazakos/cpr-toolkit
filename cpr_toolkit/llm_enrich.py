"""LLM-enriched tool suggestion.

Uses LiteLLM to route across Claude, Gemini, and OpenAI.
Strictly additive — falls back to rule-based suggest when no API key
is detected or ``--no-llm`` is active.
"""

from __future__ import annotations

import json
import logging
import os
import re
from typing import List, Optional

from cpr_toolkit.engine import suggest as rule_suggest
from cpr_toolkit.models import SuggestResult
from cpr_toolkit.registry import TOOLS

logger = logging.getLogger(__name__)

# ── LLM availability ────────────────────────────────────────────────────────

_LLM_ENV_KEYS = ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GEMINI_API_KEY")

_MODEL_PRIORITY = [
    ("ANTHROPIC_API_KEY", "anthropic/claude-sonnet-4-20250514"),
    ("GEMINI_API_KEY", "gemini/gemini-4-hydrogen"),
    ("OPENAI_API_KEY", "openai/gpt-4o-mini"),
]


def llm_available() -> bool:
    """Return True if at least one LLM API key is set."""
    return any(os.environ.get(k) for k in _LLM_ENV_KEYS)


def _pick_model() -> Optional[str]:
    """Select the highest-priority model with an available key."""
    for env_key, model_str in _MODEL_PRIORITY:
        if os.environ.get(env_key):
            return model_str
    return None


# ── Prompt ───────────────────────────────────────────────────────────────────

_SYSTEM_PROMPT = """\
You are a research tool recommender for the CPR Orbital toolkit — a suite of
{tool_count} open-source Python tools for AI-native product research.

Given a researcher's task description, recommend the 1-5 most relevant tools
from the registry below.  For each, explain *why* it fits the task in one
sentence.

Respond ONLY with a JSON array.  Each element must have:
  "name": tool name (exact match from registry),
  "score": relevance 0.0-1.0,
  "rationale": one-sentence explanation

Registry:
{registry_block}
"""


def _build_registry_block() -> str:
    lines: list[str] = []
    for t in TOOLS:
        lines.append(f"- {t.name}: {t.description} [S{t.season}, {t.method.short}]")
    return "\n".join(lines)


# ── Suggest ──────────────────────────────────────────────────────────────────


def llm_suggest(
    query: str,
    top_k: int = 5,
    model: Optional[str] = None,
) -> List[SuggestResult]:
    """LLM-powered tool recommendation with rule-based fallback.

    Parameters
    ----------
    query:
        Free-text description of a research task.
    top_k:
        Max recommendations.
    model:
        Override the auto-selected model string (LiteLLM format).
    """
    chosen_model = model or _pick_model()
    if chosen_model is None:
        logger.info("No LLM key detected — falling back to rule-based suggest.")
        return rule_suggest(query, top_k=top_k)

    try:
        from litellm import completion  # type: ignore[import-untyped]
    except ImportError:
        logger.warning("litellm not installed — falling back to rule-based suggest.")
        return rule_suggest(query, top_k=top_k)

    system = _SYSTEM_PROMPT.format(
        tool_count=len(TOOLS),
        registry_block=_build_registry_block(),
    )

    try:
        resp = completion(
            model=chosen_model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": query},
            ],
            temperature=0.2,
            max_tokens=1024,
        )
        raw = resp.choices[0].message.content.strip()
    except Exception:
        logger.exception("LLM call failed — falling back to rule-based suggest.")
        return rule_suggest(query, top_k=top_k)

    return _parse_llm_response(raw, top_k=top_k, fallback_query=query)


def _parse_llm_response(
    raw: str,
    top_k: int,
    fallback_query: str,
) -> List[SuggestResult]:
    """Parse the JSON array returned by the LLM."""
    # Strip markdown fences if present
    cleaned = re.sub(r"```(?:json)?\s*", "", raw).strip().rstrip("`")

    tool_lookup = {t.name: t for t in TOOLS}
    try:
        items = json.loads(cleaned)
    except json.JSONDecodeError:
        logger.warning("LLM returned non-JSON — falling back to rule-based suggest.")
        return rule_suggest(fallback_query, top_k=top_k)

    if not isinstance(items, list):
        return rule_suggest(fallback_query, top_k=top_k)

    results: List[SuggestResult] = []
    for item in items[:top_k]:
        name = item.get("name", "")
        tool = tool_lookup.get(name)
        if tool is None:
            continue
        results.append(
            SuggestResult(
                tool=tool,
                score=min(1.0, max(0.0, float(item.get("score", 0.5)))),
                rationale=str(item.get("rationale", "")),
            )
        )

    return results or rule_suggest(fallback_query, top_k=top_k)
