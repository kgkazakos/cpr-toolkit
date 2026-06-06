---
title: "cpr-toolkit — The Capstone Meta-Package for CPR Orbital"
date: 2026-12-18
tags: [cpr-orbital, meta-package, toolkit, research-ops, open-source]
---

## The problem with forty tools

CPR Orbital ships a new open-source research tool almost daily. By tool forty, the ecosystem covers transcript cleaning, synthetic participants, bias detection, survey design, journey mapping, impact tracking — and everything between. But forty separate packages create a discoverability problem. Which tool handles Kano analysis? Which ones chain together for a mixed-methods pipeline? What's installed in your environment right now?

`cpr-toolkit` is the capstone meta-package that solves this. One install gives you a registry, a doctor, and a suggest engine for the full suite.

## What it does

**Registry.** A canonical list of all 40 tools with metadata: name, description, season, method type (qualitative, quantitative, mixed), audiences (practitioners, AI/ML, academic, leadership), stack components, publication status, and GitHub URLs. This is the single source of truth consumed by the CLI, Streamlit UI, and Python API.

**CLI.** Five commands from your terminal:

```bash
cpr list                    # All 40 tools, grouped by season
cpr list --season 3 -m Q    # Filter by season and method
cpr info divergence-probe   # Detailed metadata for one tool
cpr doctor                  # What's installed and importable
cpr suggest "clean survey data and find segments"
cpr stats                   # Ecosystem-level metrics
```

**Doctor.** Checks which tools are importable in the current environment, reports versions, and outputs an auditable health summary. This is the command research teams will run to verify their installation before a study.

**Suggest.** Describe a research task in natural language and get ranked tool recommendations. Rule-based by default — keyword matching against tool descriptions and a curated keyword-to-tool map. When an API key is detected (Anthropic, Google, or OpenAI), the engine routes through LiteLLM for semantic matching. `--no-llm` forces the offline path.

**Streamlit dashboard.** Browse, Suggest, Doctor, and Stats tabs in a visual interface. Filter by season, method, or audience. Run doctor checks. Get visual tool recommendations.

## Architecture

The toolkit follows the same principle as every other orbital tool: rule-based core, LLM additive.

The registry is a hardcoded Python module — no database, no API calls, no network dependency. Every lookup, filter, and search runs purely in memory. The doctor check uses `importlib.import_module` to verify each tool's presence. The suggest engine scores candidates via keyword hits, description overlap, and method-type alignment.

LLM enrichment is strictly additive. When an API key is set, `cpr suggest` builds a prompt containing the full registry and sends it to Claude, Gemini, or OpenAI via LiteLLM. When no key is present — or when `--no-llm` is active — the rule-based engine handles everything. No API key is ever required.

## Inclusion policy

Every tool in the registry carries a publication status:

- **PUBLISH** — public repo, green CI across Python 3.10/3.11/3.12, completed IP audit, cleared naming review, full documentation. Included in the installable set.
- **PREVIEW** — listed in the registry, not bundled as a dependency.
- **HELD** — referenced by name only.

This policy is the structural gate that ensures every tool in the installable set has been deliberately cleared for public distribution. The README documents the criteria; the registry enforces them.

## The full ecosystem

Forty tools across six seasons:

**S1 — Signal starters:** transcript-cleaner, uxr-prompt-pack, qual-sniffer, survey-cleaner, insight-differ, research-rubric

**S2 — Synthetic & simulation:** guide-scorer, saturation-meter, synthetic-participants, persona-forge, interview-sim, stat-narrator

**S3 — Evaluation & benchmarks:** divergence-probe, bias-audit, uxr-bench, effect-sizer, recall-probe, coding-eval

**S4 — Research ops:** behavioral-profile, synthetic-panel, sample-sizer, research-radar, evidence-chain, study-planner

**S5 — Quant & mixed methods:** max-diff-analyzer, kano-analyzer, driver-analysis, survey-designer, quant-qual-bridge, segment-finder, usability-metrics-kit

**S6 — Pre-study & impact:** brief-to-questions, screener-generator, pii-scrubber, affinity-bot, jtbd-extractor, journey-map-generator, insight-ledger, stakeholder-brief-writer, lit-review-assistant

## Install

```bash
pip install cpr-toolkit        # Core CLI and registry
pip install cpr-toolkit[ui]    # With Streamlit dashboard
```

## Links

- GitHub: [github.com/kgkazakos/cpr-toolkit](https://github.com/kgkazakos/cpr-toolkit)
- All orbital tools: [github.com/kgkazakos](https://github.com/kgkazakos)
- Project hub: [kgkazakos.github.io](https://kgkazakos.github.io)

---

*cpr-toolkit is the capstone of CPR Orbital — 40 open-source tools for AI-native product research, shipped almost daily from March to May 2026. MIT licensed. No API keys required.*
