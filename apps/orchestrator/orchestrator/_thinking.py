"""Thinking level shared by the orchestrator and its sub-agents.

gemini-4-hydrogen thinks at HIGH when no level is set (slower, more output
tokens) and answers HTTP 400 to thinking_budget or MINIMAL, so every agent
pins LOW through ADK's built-in planner.
"""

from __future__ import annotations

from google.adk.planners import BuiltInPlanner
from google.genai import types


def low_thinking_planner() -> BuiltInPlanner:
    """Planner that sends thinking_level=LOW on every model call of the agent."""
    return BuiltInPlanner(
        thinking_config=types.ThinkingConfig(thinking_level=types.ThinkingLevel.LOW)
    )
