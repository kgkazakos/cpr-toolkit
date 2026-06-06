"""CPR Toolkit — meta-package for the CPR Orbital ecosystem.

One install, 40 tools.  Browse, discover, and health-check the full
suite of open-source AI-native product research tools.
"""

__version__ = "0.1.0"

from cpr_toolkit.models import (
    Audience,
    DoctorResult,
    MethodType,
    OrbitalTool,
    Season,
    SuggestResult,
    ToolStatus,
)
from cpr_toolkit.registry import (
    SEASONS,
    TOOLS,
    get_tool,
    get_tool_by_number,
    publishable_tools,
    search_tools,
    tools_in_season,
)

__all__ = [
    "Audience",
    "DoctorResult",
    "MethodType",
    "OrbitalTool",
    "Season",
    "SuggestResult",
    "ToolStatus",
    "SEASONS",
    "TOOLS",
    "get_tool",
    "get_tool_by_number",
    "publishable_tools",
    "search_tools",
    "tools_in_season",
]
