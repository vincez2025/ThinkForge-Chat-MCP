"""Analytics and insights tools (Premium)."""

from typing import Any, Optional

from . import register_tool_in_category


@register_tool_in_category("analytics", tier="premium")
async def get_stats(
    project_id: Optional[str] = None,
    date_range: Optional[dict[str, int]] = None
) -> dict[str, Any]:
    """
    Get usage statistics.
    
    Args:
        project_id: Optional project filter
        date_range: Optional {start: timestamp, end: timestamp}
    
    Returns:
        Stats object
    """
    chrome_bridge = get_stats._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "GET_STATS",
        {
            "projectId": project_id,
            "dateRange": date_range
        }
    )
    
    return response.get("result", {})


@register_tool_in_category("analytics", tier="premium")
async def get_activity_summary(days: int = 30) -> dict[str, Any]:
    """
    Get activity summary.
    
    Args:
        days: Number of days to analyze
    
    Returns:
        {timeline[], topPlatforms[], topTags[]}
    """
    chrome_bridge = get_activity_summary._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "GET_ACTIVITY_SUMMARY",
        {"days": days}
    )
    
    return response.get("result", {})


@register_tool_in_category("analytics", tier="premium")
async def get_conversation_insights(
    tags: Optional[list[str]] = None,
    platform: Optional[str] = None,
    date_range: Optional[dict[str, int]] = None
) -> dict[str, Any]:
    """
    Get aggregated insights across conversations.
    
    Args:
        tags: Filter by tags
        platform: Filter by platform
        date_range: Optional date range
    
    Returns:
        {themes[], patterns[], recommendations[]}
    """
    chrome_bridge = get_conversation_insights._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "GET_CONVERSATION_INSIGHTS",
        {
            "tags": tags,
            "platform": platform,
            "dateRange": date_range
        }
    )
    
    return response.get("result", {})
