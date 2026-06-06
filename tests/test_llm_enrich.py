"""Tests for the CPR Toolkit LLM enrichment module."""

import json

from cpr_toolkit.llm_enrich import (
    _build_registry_block,
    _parse_llm_response,
    llm_available,
)


class TestLLMAvailability:
    """Verify LLM availability detection."""

    def test_no_keys_means_unavailable(self, monkeypatch):
        monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
        monkeypatch.delenv("OPENAI_API_KEY", raising=False)
        monkeypatch.delenv("GEMINI_API_KEY", raising=False)
        assert llm_available() is False

    def test_anthropic_key_means_available(self, monkeypatch):
        monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
        assert llm_available() is True

    def test_openai_key_means_available(self, monkeypatch):
        monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
        monkeypatch.delenv("GEMINI_API_KEY", raising=False)
        monkeypatch.setenv("OPENAI_API_KEY", "sk-test")
        assert llm_available() is True


class TestRegistryBlock:
    """Verify the registry block used in the LLM prompt."""

    def test_registry_block_has_all_tools(self):
        block = _build_registry_block()
        assert "transcript-cleaner" in block
        assert "lit-review-assistant" in block

    def test_registry_block_has_season_markers(self):
        block = _build_registry_block()
        assert "[S1" in block
        assert "[S6" in block

    def test_registry_block_has_method_markers(self):
        block = _build_registry_block()
        assert "Qual" in block
        assert "Quant" in block
        assert "Mixed" in block


class TestParseLLMResponse:
    """Verify parsing of LLM JSON responses."""

    def test_parse_valid_json(self):
        raw = json.dumps([
            {"name": "transcript-cleaner", "score": 0.9, "rationale": "Best for transcripts"},
            {"name": "survey-cleaner", "score": 0.7, "rationale": "Good for surveys"},
        ])
        results = _parse_llm_response(raw, top_k=5, fallback_query="test")
        assert len(results) == 2
        assert results[0].tool.name == "transcript-cleaner"
        assert results[0].score == 0.9

    def test_parse_with_markdown_fences(self):
        raw = "```json\n" + json.dumps([
            {"name": "bias-audit", "score": 0.8, "rationale": "Finds bias"},
        ]) + "\n```"
        results = _parse_llm_response(raw, top_k=5, fallback_query="test")
        assert len(results) == 1
        assert results[0].tool.name == "bias-audit"

    def test_parse_unknown_tool_skipped(self):
        raw = json.dumps([
            {"name": "nonexistent-tool", "score": 0.9, "rationale": "Does not exist"},
            {"name": "bias-audit", "score": 0.7, "rationale": "Real tool"},
        ])
        results = _parse_llm_response(raw, top_k=5, fallback_query="test")
        assert len(results) == 1
        assert results[0].tool.name == "bias-audit"

    def test_parse_invalid_json_falls_back(self):
        raw = "This is not JSON at all."
        results = _parse_llm_response(raw, top_k=5, fallback_query="transcript cleaning")
        # Falls back to rule-based suggest
        assert isinstance(results, list)

    def test_parse_top_k_respected(self):
        items = [
            {"name": "transcript-cleaner", "score": 0.9, "rationale": "a"},
            {"name": "survey-cleaner", "score": 0.8, "rationale": "b"},
            {"name": "bias-audit", "score": 0.7, "rationale": "c"},
        ]
        raw = json.dumps(items)
        results = _parse_llm_response(raw, top_k=2, fallback_query="test")
        assert len(results) == 2

    def test_parse_score_clamped(self):
        raw = json.dumps([
            {"name": "transcript-cleaner", "score": 1.5, "rationale": "Over 1"},
        ])
        results = _parse_llm_response(raw, top_k=5, fallback_query="test")
        assert results[0].score == 1.0

    def test_parse_empty_array_falls_back(self):
        raw = "[]"
        results = _parse_llm_response(raw, top_k=5, fallback_query="transcript cleaning")
        # Falls back to rule-based
        assert isinstance(results, list)
