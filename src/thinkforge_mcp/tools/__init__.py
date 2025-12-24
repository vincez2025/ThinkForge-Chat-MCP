"""MCP Tools registration and management."""

import logging
from typing import Any, Callable

from mcp.server import Server

from ..chrome_bridge import ChromeBridge

logger = logging.getLogger(__name__)

# Tool categories and their tier requirements
TOOL_CATEGORIES = {
    "search": {"tier": "free", "tools": []},
    "memory": {"tier": "free", "tools": []},
    "tags": {"tier": "free", "tools": []},
    "folders": {"tier": "free", "tools": []},
    "projects": {"tier": "free", "tools": []},
    "conversations": {"tier": "free", "tools": []},
    "aiOrganization": {"tier": "premium", "tools": []},
    "analytics": {"tier": "premium", "tools": []},
}


def register_tool_in_category(category: str, tier: str = "free"):
    """Decorator to register a tool in a category."""
    def decorator(func: Callable) -> Callable:
        if category not in TOOL_CATEGORIES:
            TOOL_CATEGORIES[category] = {"tier": tier, "tools": []}
        TOOL_CATEGORIES[category]["tools"].append(func)
        return func
    return decorator


def register_all_tools(
    server: Server,
    chrome_bridge: ChromeBridge,
    enabled_categories: list[str],
    user_tier: str
) -> list[Callable]:
    """Register tools based on enabled categories and user tier."""
    registered_tools = []
    
    # Import all tool modules to trigger decorators
    from . import search
    from . import memory
    from . import tags
    from . import folders
    from . import projects
    from . import conversations
    from . import organization
    from . import analytics
    
    # Register tools for enabled categories
    for category, config in TOOL_CATEGORIES.items():
        # Check if category is enabled
        if category not in enabled_categories:
            logger.debug(f"Category '{category}' not enabled, skipping")
            continue
        
        # Check if user has required tier
        required_tier = config["tier"]
        if required_tier == "premium" and user_tier != "premium":
            logger.debug(
                f"Category '{category}' requires premium, user is {user_tier}"
            )
            continue
        
        # Register all tools in category
        for tool_func in config["tools"]:
            # Inject chrome_bridge into tool function
            tool_func._chrome_bridge = chrome_bridge
            server.register_tool(tool_func)
            registered_tools.append(tool_func)
            logger.info(f"Registered tool: {tool_func.__name__}")
    
    logger.info(f"Registered {len(registered_tools)} tools")
    return registered_tools
