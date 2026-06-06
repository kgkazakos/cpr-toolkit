"""CLI entry point for cpr-toolkit.

Usage:
    cpr list [--season N] [--method Q|N|M] [--audience P|AI|AC|LD]
    cpr info <tool-name>
    cpr doctor [--season N]
    cpr suggest <task-description> [--no-llm] [--top-k 5]
    cpr stats
"""

from __future__ import annotations

import click

from cpr_toolkit.engine import doctor, ecosystem_stats, suggest
from cpr_toolkit.models import Audience, MethodType, ToolStatus
from cpr_toolkit.registry import (
    SEASONS,
    TOOLS,
    get_tool,
    publishable_tools,
)

# ── Helpers ──────────────────────────────────────────────────────────────────

METHOD_MAP = {"Q": MethodType.QUALITATIVE, "N": MethodType.QUANTITATIVE, "M": MethodType.MIXED}
AUDIENCE_MAP = {"P": Audience.PRACTITIONERS, "AI": Audience.AI_ML, "AC": Audience.ACADEMIC, "LD": Audience.LEADERSHIP}

STATUS_ICONS = {ToolStatus.PUBLISH: "●", ToolStatus.PREVIEW: "○", ToolStatus.HELD: "—"}
METHOD_COLORS = {"Qual": "cyan", "Quant": "yellow", "Mixed": "magenta"}


def _method_styled(method: MethodType) -> str:
    return click.style(method.short, fg=METHOD_COLORS.get(method.short, "white"))


# ── CLI group ────────────────────────────────────────────────────────────────


@click.group()
@click.version_option(package_name="cpr-toolkit")
def cli() -> None:
    """CPR Toolkit — the meta-package for the CPR Orbital ecosystem."""


# ── list ─────────────────────────────────────────────────────────────────────


@cli.command("list")
@click.option("--season", "-s", type=int, default=None, help="Filter by season number (1-6).")
@click.option("--method", "-m", type=click.Choice(["Q", "N", "M"], case_sensitive=False), default=None, help="Filter by method type.")
@click.option("--audience", "-a", type=click.Choice(["P", "AI", "AC", "LD"], case_sensitive=False), default=None, help="Filter by audience.")
@click.option("--status", type=click.Choice(["PUBLISH", "PREVIEW", "HELD"], case_sensitive=False), default=None, help="Filter by status.")
def list_tools(season: int | None, method: str | None, audience: str | None, status: str | None) -> None:
    """List all tools in the CPR Orbital ecosystem."""
    tools = TOOLS

    if season is not None:
        tools = [t for t in tools if t.season == season]
    if method is not None:
        m = METHOD_MAP[method.upper()]
        tools = [t for t in tools if t.method == m]
    if audience is not None:
        a = AUDIENCE_MAP[audience.upper()]
        tools = [t for t in tools if a in t.audiences]
    if status is not None:
        s = ToolStatus(status.upper())
        tools = [t for t in tools if t.status == s]

    if not tools:
        click.echo("No tools match the given filters.")
        return

    current_season = -1
    for tool in tools:
        if tool.season != current_season:
            current_season = tool.season
            sn = next((s for s in SEASONS if s.number == current_season), None)
            label = sn.name if sn else f"Season {current_season}"
            click.echo(f"\n  {click.style(f'S{current_season}', bold=True)}  {label}")
            click.echo(f"  {'─' * 60}")

        icon = STATUS_ICONS.get(tool.status, "?")
        num = click.style(f"#{tool.number:>2}", dim=True)
        name = click.style(tool.name, bold=True)
        meth = _method_styled(tool.method)
        click.echo(f"  {icon} {num}  {name:<28s}  {meth}")

    click.echo(f"\n  {len(tools)} tool(s) shown.\n")


# ── info ─────────────────────────────────────────────────────────────────────


@cli.command("info")
@click.argument("name")
def info(name: str) -> None:
    """Show detailed information about a specific tool."""
    tool = get_tool(name)
    if tool is None:
        click.echo(f"  Tool '{name}' not found.  Run 'cpr list' to see all tools.")
        return

    sn = next((s for s in SEASONS if s.number == tool.season), None)
    season_label = f"S{tool.season} — {sn.name}" if sn else f"S{tool.season}"

    click.echo()
    click.echo(f"  {click.style(tool.name, bold=True)}  #{tool.number}")
    click.echo(f"  {tool.description}")
    click.echo()
    click.echo(f"  Season      {season_label}")
    click.echo(f"  Method      {tool.method.value} ({tool.method.short})")
    click.echo(f"  Stack       {', '.join(tool.stack)}")
    click.echo(f"  Audiences   {', '.join(a.value for a in tool.audiences)}")
    click.echo(f"  Status      {tool.status.value}")
    click.echo(f"  Week        {tool.week}")
    click.echo(f"  PyPI        {tool.pypi_name}")
    click.echo(f"  Import      {tool.import_name}")
    click.echo(f"  GitHub      {tool.github_url}")

    # Quick importability check
    if tool.is_importable:
        click.echo(f"  Installed   {click.style('Yes', fg='green')}")
    else:
        click.echo(f"  Installed   {click.style('No', fg='red')}")
    click.echo()


# ── doctor ───────────────────────────────────────────────────────────────────


@cli.command("doctor")
@click.option("--season", "-s", type=int, default=None, help="Check only tools in a specific season.")
@click.option("--all", "check_all", is_flag=True, default=False, help="Check all tools, not just PUBLISH.")
def doctor_cmd(season: int | None, check_all: bool) -> None:
    """Check which tools are installed and importable."""
    if check_all:
        tools = list(TOOLS)
    else:
        tools = publishable_tools()

    if season is not None:
        tools = [t for t in tools if t.season == season]

    if not tools:
        click.echo("No tools to check.")
        return

    results = doctor(tools)
    installed = sum(1 for r in results if r.installed)
    total = len(results)

    click.echo("\n  CPR Toolkit — Doctor Report")
    click.echo(f"  {'═' * 56}")

    current_season = -1
    for r in results:
        if r.tool.season != current_season:
            current_season = r.tool.season
            sn = next((s for s in SEASONS if s.number == current_season), None)
            label = sn.name if sn else f"Season {current_season}"
            click.echo(f"\n  {click.style(f'S{current_season}', bold=True)}  {label}")

        if r.installed:
            ver = f"  v{r.version}" if r.version else ""
            icon = click.style("✓", fg="green")
            click.echo(f"  {icon}  {r.tool.name:<28s}{ver}")
        else:
            icon = click.style("✗", fg="red")
            click.echo(f"  {icon}  {r.tool.name:<28s}  not installed")

    click.echo(f"\n  {'─' * 56}")
    pct = int(installed / total * 100) if total else 0
    color = "green" if pct == 100 else ("yellow" if pct >= 50 else "red")
    click.echo(f"  {click.style(f'{installed}/{total}', fg=color)} tools installed ({pct}%)\n")


# ── suggest ──────────────────────────────────────────────────────────────────


@cli.command("suggest")
@click.argument("task", nargs=-1, required=True)
@click.option("--no-llm", is_flag=True, default=False, help="Force rule-based recommendation (skip LLM).")
@click.option("--top-k", "-k", type=int, default=5, help="Number of recommendations.")
def suggest_cmd(task: tuple[str, ...], no_llm: bool, top_k: int) -> None:
    """Suggest tools for a research task.

    TASK is a free-text description of what you want to accomplish.
    """
    query = " ".join(task)

    if no_llm:
        results = suggest(query, top_k=top_k)
    else:
        from cpr_toolkit.llm_enrich import llm_available, llm_suggest

        if llm_available():
            results = llm_suggest(query, top_k=top_k)
        else:
            results = suggest(query, top_k=top_k)

    if not results:
        click.echo("  No matching tools found.  Try rephrasing your task description.")
        return

    click.echo(f"\n  Suggested tools for: \"{query}\"\n")
    for i, r in enumerate(results, 1):
        score_bar = "█" * int(r.score * 10) + "░" * (10 - int(r.score * 10))
        click.echo(f"  {i}. {click.style(r.tool.name, bold=True)}  [{score_bar}] {r.score:.0%}")
        click.echo(f"     {r.tool.description}")
        click.echo(f"     {click.style(r.rationale, dim=True)}")
        click.echo()


# ── stats ────────────────────────────────────────────────────────────────────


@cli.command("stats")
def stats_cmd() -> None:
    """Show aggregate statistics about the CPR Orbital ecosystem."""
    s = ecosystem_stats()
    click.echo("\n  CPR Orbital Ecosystem")
    click.echo(f"  {'═' * 40}")
    click.echo(f"  Total tools       {s['total']}")
    click.echo(f"  Publishable       {s['publishable']}")
    click.echo(f"  Seasons           {s['seasons']}")
    click.echo()
    click.echo("  By method")
    for m, c in s["by_method"].items():
        click.echo(f"    {m:<12s}  {c}")
    click.echo()
    click.echo("  By season")
    for label, c in s["by_season"].items():
        click.echo(f"    {label:<12s}  {c} tools")
    click.echo()
    click.echo("  By stack")
    for st, c in list(s["by_stack"].items())[:6]:
        click.echo(f"    {st:<12s}  {c}")
    click.echo()


# ── Entry point ──────────────────────────────────────────────────────────────


def main() -> None:
    cli()


if __name__ == "__main__":
    main()
