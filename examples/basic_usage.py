"""Basic usage of the CPR Toolkit.

Demonstrates registry browsing, search, doctor check, and suggest.
"""

from cpr_toolkit import (
    SEASONS,
    TOOLS,
    get_tool,
    publishable_tools,
    search_tools,
    tools_in_season,
)
from cpr_toolkit.engine import doctor, ecosystem_stats, suggest


def main():
    # ── Browse the ecosystem ─────────────────────────────────────────────
    print(f"CPR Orbital: {len(TOOLS)} tools across {len(SEASONS)} seasons\n")

    for season in SEASONS:
        tools = tools_in_season(season.number)
        print(f"  {season.label} — {season.name} ({len(tools)} tools)")

    # ── Look up a specific tool ──────────────────────────────────────────
    print("\n--- Tool lookup ---")
    tool = get_tool("divergence-probe")
    if tool:
        print(f"  {tool.name} (#{tool.number})")
        print(f"  {tool.description}")
        print(f"  Season: S{tool.season}, Method: {tool.method.value}")

    # ── Search by keyword ────────────────────────────────────────────────
    print("\n--- Keyword search: 'survey' ---")
    results = search_tools("survey")
    for t in results:
        print(f"  #{t.number} {t.name}")

    # ── Suggest tools for a task ─────────────────────────────────────────
    print("\n--- Suggest: 'clean and segment survey data' ---")
    suggestions = suggest("clean and segment survey data", top_k=3)
    for s in suggestions:
        print(f"  {s.tool.name} ({s.score:.0%}) — {s.rationale}")

    # ── Doctor check ─────────────────────────────────────────────────────
    print("\n--- Doctor check (first 5 tools) ---")
    results = doctor(tools=list(TOOLS[:5]))
    for r in results:
        status = "installed" if r.installed else "not installed"
        print(f"  {r.tool.name}: {status}")

    # ── Ecosystem stats ──────────────────────────────────────────────────
    print("\n--- Ecosystem stats ---")
    stats = ecosystem_stats()
    print(f"  Total: {stats['total']}")
    print(f"  By method: {stats['by_method']}")


if __name__ == "__main__":
    main()
