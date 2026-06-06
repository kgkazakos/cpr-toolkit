"""Tests for the CPR Toolkit engine — doctor and suggest."""


from cpr_toolkit.engine import doctor, ecosystem_stats, suggest
from cpr_toolkit.models import DoctorResult, SuggestResult
from cpr_toolkit.registry import get_tool


class TestDoctor:
    """Verify doctor check behaviour."""

    def test_doctor_returns_results_for_all_tools(self):
        results = doctor()
        assert len(results) == 40

    def test_doctor_result_type(self):
        results = doctor()
        assert all(isinstance(r, DoctorResult) for r in results)

    def test_doctor_subset(self):
        subset = [get_tool("transcript-cleaner"), get_tool("survey-cleaner")]
        results = doctor(tools=subset)
        assert len(results) == 2

    def test_doctor_result_has_tool(self):
        results = doctor()
        for r in results:
            assert r.tool is not None
            assert r.tool.name

    def test_doctor_installed_is_bool(self):
        results = doctor()
        for r in results:
            assert isinstance(r.installed, bool)


class TestSuggest:
    """Verify rule-based suggest engine."""

    def test_suggest_returns_results(self):
        results = suggest("clean survey data")
        assert len(results) > 0

    def test_suggest_result_type(self):
        results = suggest("transcript analysis")
        assert all(isinstance(r, SuggestResult) for r in results)

    def test_suggest_transcript_finds_cleaner(self):
        results = suggest("clean messy transcripts")
        names = [r.tool.name for r in results]
        assert "transcript-cleaner" in names

    def test_suggest_survey_finds_survey_tools(self):
        results = suggest("design a survey with bias checking")
        names = [r.tool.name for r in results]
        assert any("survey" in n for n in names)

    def test_suggest_persona_finds_synthetic(self):
        results = suggest("generate synthetic personas")
        names = [r.tool.name for r in results]
        assert any("persona" in n or "synthetic" in n for n in names)

    def test_suggest_top_k_respected(self):
        results = suggest("research task", top_k=3)
        assert len(results) <= 3

    def test_suggest_scores_normalised(self):
        results = suggest("transcript analysis")
        for r in results:
            assert 0.0 <= r.score <= 1.0

    def test_suggest_has_rationale(self):
        results = suggest("bias detection in interviews")
        for r in results:
            assert r.rationale

    def test_suggest_nonsense_returns_empty(self):
        results = suggest("xyzzy foobar blargh")
        assert len(results) == 0

    def test_suggest_journey_mapping(self):
        results = suggest("create a journey map from research data")
        names = [r.tool.name for r in results]
        assert "journey-map-generator" in names

    def test_suggest_pii(self):
        results = suggest("redact PII from transcripts")
        names = [r.tool.name for r in results]
        assert "pii-scrubber" in names

    def test_suggest_impact(self):
        results = suggest("track research impact on decisions")
        names = [r.tool.name for r in results]
        assert "insight-ledger" in names

    def test_suggest_jtbd(self):
        results = suggest("extract jobs to be done from interviews")
        names = [r.tool.name for r in results]
        assert "jtbd-extractor" in names


class TestEcosystemStats:
    """Verify ecosystem statistics."""

    def test_stats_total(self):
        s = ecosystem_stats()
        assert s["total"] == 40

    def test_stats_publishable(self):
        s = ecosystem_stats()
        assert s["publishable"] == 40

    def test_stats_seasons(self):
        s = ecosystem_stats()
        assert s["seasons"] == 6

    def test_stats_by_method_keys(self):
        s = ecosystem_stats()
        assert set(s["by_method"].keys()) == {"Qual", "Quant", "Mixed"}

    def test_stats_by_season_keys(self):
        s = ecosystem_stats()
        assert "S1" in s["by_season"]
        assert "S6" in s["by_season"]

    def test_stats_by_method_sums_to_total(self):
        s = ecosystem_stats()
        assert sum(s["by_method"].values()) == 40

    def test_stats_by_stack_has_entries(self):
        s = ecosystem_stats()
        assert len(s["by_stack"]) >= 4
