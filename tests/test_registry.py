"""Tests for the CPR Toolkit registry."""


from cpr_toolkit.models import Audience, MethodType, ToolStatus
from cpr_toolkit.registry import (
    SEASONS,
    TOOLS,
    get_tool,
    get_tool_by_number,
    publishable_tools,
    search_tools,
    tools_in_season,
)


class TestRegistryIntegrity:
    """Verify the registry is well-formed and internally consistent."""

    def test_tool_count(self):
        assert len(TOOLS) == 40

    def test_season_count(self):
        assert len(SEASONS) == 6

    def test_unique_tool_numbers(self):
        numbers = [t.number for t in TOOLS]
        assert len(numbers) == len(set(numbers)), "Duplicate tool numbers detected"

    def test_unique_tool_names(self):
        names = [t.name for t in TOOLS]
        assert len(names) == len(set(names)), "Duplicate tool names detected"

    def test_tool_numbers_sequential(self):
        numbers = sorted(t.number for t in TOOLS)
        assert numbers == list(range(1, 41))

    def test_every_tool_has_season(self):
        valid_seasons = {s.number for s in SEASONS}
        for tool in TOOLS:
            assert tool.season in valid_seasons, f"{tool.name} has invalid season {tool.season}"

    def test_every_tool_has_description(self):
        for tool in TOOLS:
            assert len(tool.description) > 10, f"{tool.name} has a short/missing description"

    def test_every_tool_has_stack(self):
        for tool in TOOLS:
            assert len(tool.stack) >= 1, f"{tool.name} has no stack entries"

    def test_every_tool_has_audiences(self):
        for tool in TOOLS:
            assert len(tool.audiences) >= 1, f"{tool.name} has no audiences"

    def test_every_tool_has_week(self):
        for tool in TOOLS:
            assert tool.week, f"{tool.name} has no week assigned"


class TestSeasonDistribution:
    """Verify tool distribution across seasons."""

    def test_s1_count(self):
        assert len(tools_in_season(1)) == 6

    def test_s2_count(self):
        assert len(tools_in_season(2)) == 6

    def test_s3_count(self):
        assert len(tools_in_season(3)) == 6

    def test_s4_count(self):
        assert len(tools_in_season(4)) == 6

    def test_s5_count(self):
        assert len(tools_in_season(5)) == 7

    def test_s6_count(self):
        assert len(tools_in_season(6)) == 9

    def test_all_seasons_covered(self):
        for s in SEASONS:
            tools = tools_in_season(s.number)
            assert len(tools) >= 1, f"Season {s.number} has no tools"


class TestMethodCoverage:
    """Verify method type distribution."""

    def test_has_qualitative(self):
        qual = [t for t in TOOLS if t.method == MethodType.QUALITATIVE]
        assert len(qual) >= 10

    def test_has_quantitative(self):
        quant = [t for t in TOOLS if t.method == MethodType.QUANTITATIVE]
        assert len(quant) >= 5

    def test_has_mixed(self):
        mixed = [t for t in TOOLS if t.method == MethodType.MIXED]
        assert len(mixed) >= 3


class TestLookups:
    """Verify lookup functions."""

    def test_get_tool_by_name(self):
        tool = get_tool("transcript-cleaner")
        assert tool is not None
        assert tool.number == 1

    def test_get_tool_by_name_not_found(self):
        assert get_tool("nonexistent-tool") is None

    def test_get_tool_by_number(self):
        tool = get_tool_by_number(1)
        assert tool is not None
        assert tool.name == "transcript-cleaner"

    def test_get_tool_by_number_not_found(self):
        assert get_tool_by_number(999) is None

    def test_publishable_tools(self):
        pub = publishable_tools()
        assert len(pub) == 40  # All tools are PUBLISH status
        for t in pub:
            assert t.status == ToolStatus.PUBLISH


class TestSearch:
    """Verify keyword search."""

    def test_search_transcript(self):
        results = search_tools("transcript")
        names = [t.name for t in results]
        assert "transcript-cleaner" in names

    def test_search_survey(self):
        results = search_tools("survey")
        names = [t.name for t in results]
        assert "survey-cleaner" in names
        assert "survey-designer" in names

    def test_search_empty(self):
        results = search_tools("xyznonexistent")
        assert len(results) == 0

    def test_search_case_insensitive(self):
        results = search_tools("TRANSCRIPT")
        assert len(results) > 0

    def test_search_multi_word(self):
        results = search_tools("bias detection")
        assert len(results) > 0


class TestToolMetadata:
    """Verify specific tool metadata is correct."""

    def test_transcript_cleaner_details(self):
        t = get_tool("transcript-cleaner")
        assert t.season == 1
        assert t.method == MethodType.QUALITATIVE
        assert "CLI" in t.stack
        assert Audience.PRACTITIONERS in t.audiences

    def test_divergence_probe_is_s3(self):
        t = get_tool("divergence-probe")
        assert t is not None
        assert t.season == 3

    def test_kano_analyzer_is_s5(self):
        t = get_tool("kano-analyzer")
        assert t is not None
        assert t.season == 5

    def test_pii_scrubber_is_s6(self):
        t = get_tool("pii-scrubber")
        assert t is not None
        assert t.season == 6

    def test_insight_ledger_is_s6(self):
        t = get_tool("insight-ledger")
        assert t is not None
        assert t.season == 6

    def test_journey_map_number(self):
        t = get_tool("journey-map-generator")
        assert t is not None
        assert t.number == 37

    def test_github_url_format(self):
        t = get_tool("transcript-cleaner")
        assert t.github_url == "https://github.com/kgkazakos/transcript-cleaner"

    def test_import_name_format(self):
        t = get_tool("transcript-cleaner")
        assert t.import_name == "transcript_cleaner"
