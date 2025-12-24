"""Search and discovery tools."""

from typing import Any, Optional

from . import register_tool_in_category


@register_tool_in_category("search", tier="free")
async def search_conversations(
    query: str,
    platforms: Optional[list[str]] = None,
    tags: Optional[list[str]] = None,
    limit: int = 50
) -> list[dict[str, Any]]:
    """
    Search across all AI conversations.
    
    Args:
        query: Text to search for in titles and content
        platforms: Filter by platforms (e.g., ["chatgpt", "claude"])
        tags: Filter by tags (AND logic)
        limit: Maximum results to return
    
    Returns:
        List of matching conversations with metadata
    """
    chrome_bridge = search_conversations._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "SEARCH_CONVERSATIONS",
        {
            "query": query,
            "platforms": platforms,
            "tags": tags,
            "limit": limit
        }
    )
    
    return response.get("result", [])


@register_tool_in_category("search", tier="free")
async def find_by_tag(tags: list[str]) -> list[dict[str, Any]]:
    """
    Find conversations by tag(s).
    
    Args:
        tags: Array of tags (AND logic)
    
    Returns:
        Matching conversations
    """
    chrome_bridge = find_by_tag._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "GET_CONVERSATIONS_BY_TAG",
        {"tags": tags}
    )
    
    return response.get("result", [])


@register_tool_in_category("search", tier="free")
async def get_recent(
    platform: Optional[str] = None,
    limit: int = 20,
    since: Optional[int] = None
) -> list[dict[str, Any]]:
    """
    Get recent conversations.
    
    Args:
        platform: Optional platform filter
        limit: Max results (default: 20)
        since: Timestamp (optional)
    
    Returns:
        Recent conversations
    """
    chrome_bridge = get_recent._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "GET_RECENT",
        {
            "platform": platform,
            "limit": limit,
            "since": since
        }
    )
    
    return response.get("result", [])
