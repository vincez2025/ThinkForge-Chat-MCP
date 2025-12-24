"""Memory and context tools."""

from typing import Any, Optional

from . import register_tool_in_category


@register_tool_in_category("memory", tier="free")
async def recall_context(
    topic: str,
    max_conversations: int = 10
) -> dict[str, Any]:
    """
    Recall everything discussed about a topic across all platforms.
    
    Args:
        topic: Topic to recall (e.g., "Python debugging")
        max_conversations: Max conversations to analyze
    
    Returns:
        {
            "summary": "High-level summary",
            "key_points": ["point1", "point2"],
            "related_conversations": [{id, title, platform, url}],
            "suggested_tags": ["tag1", "tag2"]
        }
    """
    chrome_bridge = recall_context._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "GET_CONTEXT",
        {
            "topic": topic,
            "maxConversations": max_conversations
        }
    )
    
    return response.get("result", {})


@register_tool_in_category("memory", tier="free")
async def get_conversation_details(conversation_id: str) -> dict[str, Any]:
    """
    Get full conversation details.
    
    Args:
        conversation_id: Conversation UUID
    
    Returns:
        Conversation object with metadata
    """
    chrome_bridge = get_conversation_details._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "GET_CONVERSATION",
        {"conversationId": conversation_id}
    )
    
    return response.get("result", {})


@register_tool_in_category("memory", tier="free")
async def get_conversation_summary(conversation_id: str) -> dict[str, Any]:
    """
    Get high-level summary of conversation.
    
    Args:
        conversation_id: Conversation UUID
    
    Returns:
        {title, platform, tags, qaPairCount, keyTopics[]}
    """
    chrome_bridge = get_conversation_summary._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "GET_CONVERSATION_SUMMARY",
        {"conversationId": conversation_id}
    )
    
    return response.get("result", {})
