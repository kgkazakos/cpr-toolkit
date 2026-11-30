# cpr-toolkit

**Meta-package for the CPR Orbital ecosystem — browse, discover, and health-check 40 open-source AI-native product research tools.**

`cpr-toolkit` is the capstone of CPR Orbital: a single package that provides a registry, CLI, and Streamlit dashboard for the full suite of tools shipped almost daily from March to May 2026.

---

## What it does

- **Registry** — canonical metadata for all 40 tools: name, description, season, method type, audiences, stack, and publication status.
- **CLI** — `cpr list`, `cpr info`, `cpr doctor`, `cpr suggest`, and `cpr stats` from your terminal.
- **Doctor** — checks which tools are installed and importable in your environment.
- **Suggest** — describe a research task in natural language and get ranked tool recommendations (rule-based by default, LLM-enriched when API keys are present).
- **Streamlit UI** — visual dashboard with browse, suggest, doctor, and stats tabs.

---

## Install

```bash
pip install cpr-toolkit
```

With Streamlit UI:

```bash
pip install cpr-toolkit[ui]
```

---

## CLI usage

```bash
# List all 40 tools
cpr list

# Filter by season, method, or audience
cpr list --season 3
cpr list --method Q
cpr list --audience AI

# Get details on a specific tool
cpr info transcript-cleaner

# Check which tools are installed
cpr doctor

# Get tool recommendations for a research task
cpr suggest "clean survey data and find behavioural segments"

# Use LLM enrichment for smarter suggestions
cpr suggest "design a mixed-methods study with synthetic participants"

# Force rule-based only (skip LLM even if keys are present)
cpr suggest --no-llm "bias detection in interviews"

# Ecosystem statistics
cpr stats
```

---

## Streamlit UI

```bash
streamlit run -m cpr_toolkit.ui
```

The dashboard provides four tabs: **Browse** (filter and explore all tools), **Suggest** (natural-language tool recommendations), **Doctor** (installation health check), and **Stats** (ecosystem metrics).

---

## Python API

```python
from cpr_toolkit import TOOLS, SEASONS, get_tool, search_tools, tools_in_season
from cpr_toolkit.engine import doctor, suggest, ecosystem_stats

# Browse
for tool in TOOLS:
    print(f"#{tool.number} {tool.name} — {tool.description}")

# Lookup
tool = get_tool("divergence-probe")
print(tool.method, tool.season, tool.audiences)

# Search
results = search_tools("survey")

# Suggest
recommendations = suggest("segment users from survey data", top_k=3)
for r in recommendations:
    print(f"{r.tool.name} ({r.score:.0%}) — {r.rationale}")

# Doctor
for result in doctor():
    print(f"{result.tool.name}: {'✓' if result.installed else '✗'}")

# Stats
stats = ecosystem_stats()
print(stats["by_method"])  # {'Qual': 23, 'Quant': 10, 'Mixed': 7}
```

---

## The 40 tools

### S1 — Signal starters

| # | Tool | Method | Description |
|---|------|--------|-------------|
| 1 | `transcript-cleaner` | Qual | Fixes diarization errors, speaker gaps and messy turn-taking |
| 2 | `uxr-prompt-pack` | Qual | Versioned LLM prompt library with built-in output evals |
| 3 | `qual-sniffer` | Qual | Detects methodological weaknesses in discussion guides |
| 4 | `survey-cleaner` | Quant | Removes speeders, straight-liners and gibberish open-ends |
| 5 | `insight-differ` | Qual | Surfaces contradictions, overlaps, and gaps between reports |
| 6 | `research-rubric` | Qual | Evaluates research quality across saturation, bias, evidence |

### S2 — Synthetic & simulation

| # | Tool | Method | Description |
|---|------|--------|-------------|
| 7 | `guide-scorer` | Qual | Scores discussion guides across eight quality dimensions |
| 8 | `saturation-meter` | Qual | Estimates thematic saturation — stop-point guidance |
| 9 | `synthetic-participants` | Qual | Generates richly profiled synthetic research participants |
| 10 | `persona-forge` | Qual | Controlled persona generation with consistency validation |
| 11 | `interview-sim` | Qual | Simulates full user interview sessions with auto-coding |
| 12 | `stat-narrator` | Quant | Translates statistical outputs into plain-language narratives |

### S3 — Evaluation & benchmarks

| # | Tool | Method | Description |
|---|------|--------|-------------|
| 13 | `divergence-probe` | Qual | Lightweight Say-Do Gap detection on any transcript |
| 14 | `bias-audit` | Qual | Detects interviewer bias patterns across transcript corpora |
| 15 | `uxr-bench` | Qual | Benchmark dataset for LLM qualitative research tasks |
| 16 | `effect-sizer` | Quant | Calculates and contextualises effect sizes with rationale |
| 17 | `recall-probe` | Qual | Detects say-do inconsistencies across longitudinal waves |
| 18 | `coding-eval` | Qual | Measures LLM coding accuracy against human coders |

### S4 — Research ops

| # | Tool | Method | Description |
|---|------|--------|-------------|
| 19 | `behavioral-profile` | Mixed | Models participant behavioural tendencies and contradictions |
| 20 | `synthetic-panel` | Qual | Manages a persistent panel of synthetic participants |
| 21 | `sample-sizer` | Quant | AI-assisted sample size calculator with power analysis |
| 22 | `research-radar` | Mixed | Automated trend monitor with weekly domain signals |
| 23 | `evidence-chain` | Qual | Tracks claim-to-evidence provenance chains |
| 24 | `study-planner` | Mixed | AI-assisted study scoping, timeline, and resource estimation |

### S5 — Quant & mixed methods

| # | Tool | Method | Description |
|---|------|--------|-------------|
| 25 | `max-diff-analyzer` | Quant | MaxDiff preference analysis with segmentation |
| 26 | `kano-analyzer` | Quant | Kano model feature classification with LLM analysis |
| 27 | `driver-analysis` | Quant | Key driver analysis of satisfaction and outcomes |
| 28 | `survey-designer` | Quant | AI-assisted survey generation with bias detection |
| 29 | `quant-qual-bridge` | Mixed | Links quantitative segments to qualitative insight threads |
| 30 | `segment-finder` | Quant | Automated behavioural segmentation with LLM profiles |
| 31 | `usability-metrics-kit` | Quant | Calculates and benchmarks SUS, UMUX, SUPR-Q scores |

### S6 — Pre-study & impact

| # | Tool | Method | Description |
|---|------|--------|-------------|
| 32 | `brief-to-questions` | Qual | Converts PM briefs into methodologically sound research questions |
| 33 | `screener-generator` | Qual | Generates recruitment screeners with quota logic |
| 34 | `pii-scrubber` | Qual | De-identifies transcripts and research data |
| 35 | `affinity-bot` | Qual | LLM-powered affinity diagramming from raw notes |
| 36 | `jtbd-extractor` | Qual | Pulls Jobs-to-Be-Done statements from transcripts |
| 37 | `journey-map-generator` | Mixed | Scaffolds journey maps from coded research data |
| 38 | `insight-ledger` | Mixed | Tracks insight-to-decision impact |
| 39 | `stakeholder-brief-writer` | Qual | Auto-generates one-page executive summaries |
| 40 | `lit-review-assistant` | Qual | Summarises HCI/AI papers with citation scaffolding |

---

## Inclusion policy

`cpr-toolkit` v1 bundles tools with **PUBLISH** status. A tool earns PUBLISH status when it meets all of the following:

1. **Public repository** — source code is available on GitHub under MIT license.
2. **CI-green** — all tests pass on Python 3.10, 3.11, and 3.12.
3. **IP-audited** — tool scope has been reviewed for separation from employer-internal systems, held-back patents, and ongoing disclosures.
4. **Naming-cleared** — tool name has been reviewed for proximity to employer IP and renamed where necessary.
5. **Documentation-complete** — README includes install, usage, and CPR ecosystem section.

Tools at PREVIEW status are listed in the registry but not bundled as dependencies. Tools at HELD status are referenced by name only. This policy ensures that every tool in the installable set has been deliberately cleared for public distribution.

---

## LLM enrichment

The `suggest` command uses LLM enrichment by default when an API key is detected. Supported backends:

- `ANTHROPIC_API_KEY` → Claude (anthropic/claude-sonnet-4-20250514)
- `GEMINI_API_KEY` → Gemini (gemini/gemini-4-hydrogen)
- `OPENAI_API_KEY` → OpenAI (openai/gpt-4o-mini)

When no key is set, `suggest` falls back to rule-based keyword matching. Use `--no-llm` to force the offline path.

Every tool in the CPR Orbital ecosystem follows the same principle: **rule-based core, LLM additive.** No API key is ever required.

---

## Part of the CPR Ecosystem

`cpr-toolkit` is the capstone meta-package of the CPR Orbital series — 40 open-source tools for AI-native product research, shipped almost daily from March to May 2026.

CPR Orbital sits alongside the core CPR research projects:

- **CausalTrack** — multimodal Say-Do Gap detection
- **Synthetic User Council** — agent-led ecosystem simulation
- **Co-Reasoning Canvas** — human-AI collaborative sensemaking

All orbital tools: [github.com/kgkazakos](https://github.com/kgkazakos)
Project hub: [kgkazakos.github.io](https://kgkazakos.github.io)

---

## License

MIT
