"""CLI adapters for different orchestrators."""

from .base import CLIAdapter
from .claude import ClaudeAdapter
from .gemini import GeminiAdapter
from .copilot import CopilotAdapter
from .aider import AiderAdapter

__all__ = [
    "CLIAdapter",
    "ClaudeAdapter",
    "GeminiAdapter",
    "CopilotAdapter",
    "AiderAdapter",
]
