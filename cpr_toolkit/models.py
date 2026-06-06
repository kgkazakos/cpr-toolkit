"""Data models for the CPR Toolkit registry."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


class MethodType(str, Enum):
    """Research method classification."""

    QUALITATIVE = "Qualitative"
    QUANTITATIVE = "Quantitative"
    MIXED = "Mixed"

    @property
    def short(self) -> str:
        return {"Qualitative": "Qual", "Quantitative": "Quant", "Mixed": "Mixed"}[
            self.value
        ]

    @property
    def code(self) -> str:
        return {"Qualitative": "Q", "Quantitative": "N", "Mixed": "M"}[self.value]


class Audience(str, Enum):
    """Target audience classification."""

    PRACTITIONERS = "Practitioners"
    AI_ML = "AI / ML"
    ACADEMIC = "Academic"
    LEADERSHIP = "Leadership"

    @property
    def code(self) -> str:
        return {
            "Practitioners": "P",
            "AI / ML": "AI",
            "Academic": "AC",
            "Leadership": "LD",
        }[self.value]


class ToolStatus(str, Enum):
    """Publication status for toolkit inclusion."""

    PUBLISH = "PUBLISH"
    PREVIEW = "PREVIEW"
    HELD = "HELD"


@dataclass
class Season:
    """A thematic season grouping orbital tools."""

    number: int
    name: str
    dates: str
    color: str
    description: str = ""

    @property
    def label(self) -> str:
        return f"S{self.number}"


@dataclass
class OrbitalTool:
    """Metadata for a single CPR orbital tool."""

    number: int
    name: str
    description: str
    season: int
    method: MethodType
    stack: List[str] = field(default_factory=list)
    audiences: List[Audience] = field(default_factory=list)
    status: ToolStatus = ToolStatus.PUBLISH
    pypi_name: Optional[str] = None
    import_name: Optional[str] = None
    github_url: Optional[str] = None
    week: str = ""

    def __post_init__(self) -> None:
        if self.pypi_name is None:
            self.pypi_name = self.name
        if self.import_name is None:
            self.import_name = self.name.replace("-", "_")
        if self.github_url is None:
            self.github_url = f"https://github.com/kgkazakos/{self.name}"

    @property
    def is_importable(self) -> bool:
        """Check whether this tool can be imported in the current environment."""
        try:
            __import__(self.import_name)
            return True
        except ImportError:
            return False


@dataclass
class DoctorResult:
    """Result of a doctor check for a single tool."""

    tool: OrbitalTool
    installed: bool
    version: Optional[str] = None
    error: Optional[str] = None


@dataclass
class SuggestResult:
    """A tool recommendation from the suggest engine."""

    tool: OrbitalTool
    score: float
    rationale: str
