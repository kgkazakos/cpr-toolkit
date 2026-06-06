"""Tests for the CPR Toolkit CLI."""

import pytest
from click.testing import CliRunner

from cpr_toolkit.cli import cli


@pytest.fixture
def runner():
    return CliRunner()


class TestCLIList:
    """Verify the 'list' command."""

    def test_list_all(self, runner):
        result = runner.invoke(cli, ["list"])
        assert result.exit_code == 0
        assert "40 tool(s) shown" in result.output

    def test_list_season_filter(self, runner):
        result = runner.invoke(cli, ["list", "--season", "1"])
        assert result.exit_code == 0
        assert "6 tool(s) shown" in result.output

    def test_list_method_filter(self, runner):
        result = runner.invoke(cli, ["list", "--method", "N"])
        assert result.exit_code == 0
        assert "tool(s) shown" in result.output

    def test_list_audience_filter(self, runner):
        result = runner.invoke(cli, ["list", "--audience", "AC"])
        assert result.exit_code == 0
        assert "tool(s) shown" in result.output

    def test_list_status_filter(self, runner):
        result = runner.invoke(cli, ["list", "--status", "PUBLISH"])
        assert result.exit_code == 0
        assert "40 tool(s) shown" in result.output

    def test_list_combined_filters(self, runner):
        result = runner.invoke(cli, ["list", "--season", "1", "--method", "Q"])
        assert result.exit_code == 0

    def test_list_no_match(self, runner):
        result = runner.invoke(cli, ["list", "--season", "1", "--method", "M"])
        assert result.exit_code == 0
        assert "No tools match" in result.output


class TestCLIInfo:
    """Verify the 'info' command."""

    def test_info_existing_tool(self, runner):
        result = runner.invoke(cli, ["info", "transcript-cleaner"])
        assert result.exit_code == 0
        assert "transcript-cleaner" in result.output
        assert "Season" in result.output

    def test_info_nonexistent_tool(self, runner):
        result = runner.invoke(cli, ["info", "fake-tool"])
        assert result.exit_code == 0
        assert "not found" in result.output

    def test_info_shows_github_url(self, runner):
        result = runner.invoke(cli, ["info", "survey-cleaner"])
        assert "github.com/kgkazakos/survey-cleaner" in result.output

    def test_info_shows_method(self, runner):
        result = runner.invoke(cli, ["info", "transcript-cleaner"])
        assert "Qualitative" in result.output


class TestCLIDoctor:
    """Verify the 'doctor' command."""

    def test_doctor_runs(self, runner):
        result = runner.invoke(cli, ["doctor"])
        assert result.exit_code == 0
        assert "Doctor Report" in result.output

    def test_doctor_season_filter(self, runner):
        result = runner.invoke(cli, ["doctor", "--season", "1"])
        assert result.exit_code == 0

    def test_doctor_shows_count(self, runner):
        result = runner.invoke(cli, ["doctor"])
        assert "tools installed" in result.output


class TestCLISuggest:
    """Verify the 'suggest' command."""

    def test_suggest_basic(self, runner):
        result = runner.invoke(cli, ["suggest", "clean", "transcripts"])
        assert result.exit_code == 0
        assert "transcript-cleaner" in result.output

    def test_suggest_no_llm(self, runner):
        result = runner.invoke(cli, ["suggest", "--no-llm", "survey", "design"])
        assert result.exit_code == 0

    def test_suggest_top_k(self, runner):
        result = runner.invoke(cli, ["suggest", "-k", "2", "research", "analysis"])
        assert result.exit_code == 0

    def test_suggest_no_match(self, runner):
        result = runner.invoke(cli, ["suggest", "xyzzy", "foobar"])
        assert result.exit_code == 0
        assert "No matching tools" in result.output


class TestCLIStats:
    """Verify the 'stats' command."""

    def test_stats_runs(self, runner):
        result = runner.invoke(cli, ["stats"])
        assert result.exit_code == 0
        assert "40" in result.output

    def test_stats_shows_methods(self, runner):
        result = runner.invoke(cli, ["stats"])
        assert "Qual" in result.output
        assert "Quant" in result.output

    def test_stats_shows_seasons(self, runner):
        result = runner.invoke(cli, ["stats"])
        assert "S1" in result.output
        assert "S6" in result.output


class TestCLIVersion:
    """Verify version flag."""

    def test_version(self, runner):
        result = runner.invoke(cli, ["--version"])
        assert result.exit_code == 0
        assert "0.1.0" in result.output
