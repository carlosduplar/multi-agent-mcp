"""
Gradio UI for Delegation MCP.

Contains:
- Monitor tab: Live delegation activity monitoring
- Configuration tab: Runtime agent and routing rules management
- Main app: Integrated multi-tab interface
"""

from .app import create_app, main
from .config_tab import create_config_tab
from .config_manager import ConfigurationManager

__all__ = [
    "create_app",
    "main",
    "create_config_tab",
    "ConfigurationManager",
]
