"""Tag management tools."""

from typing import Any

from . import register_tool_in_category


@register_tool_in_category("tags", tier="free")
async def add_tag(conversation_id: str, tag: str) -> dict[str, Any]:
    """
    Add tag to conversation.
    
    Args:
        conversation_id: Conversation UUID
        tag: Tag name (lowercase, alphanumeric + hyphens)
    
    Returns:
        {success: true, conversation}
    """
    chrome_bridge = add_tag._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "ADD_TAG",
        {
            "conversationId": conversation_id,
            "tag": tag
        }
    )
    
    return response.get("result", {})


@register_tool_in_category("tags", tier="free")
async def remove_tag(conversation_id: str, tag: str) -> dict[str, Any]:
    """
    Remove tag from conversation.
    
    Args:
        conversation_id: Conversation UUID
        tag: Tag name
    
    Returns:
        {success: true, conversation}
    """
    chrome_bridge = remove_tag._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "REMOVE_TAG",
        {
            "conversationId": conversation_id,
            "tag": tag
        }
    )
    
    return response.get("result", {})


@register_tool_in_category("tags", tier="free")
async def get_all_tags() -> list[dict[str, Any]]:
    """
    Get all unique tags with usage counts.
    
    Returns:
        [{tag, count, lastUsed}, ...]
    """
    chrome_bridge = get_all_tags._chrome_bridge
    
    response = await chrome_bridge.send_command("GET_ALL_TAGS", {})
    
    return response.get("result", [])
