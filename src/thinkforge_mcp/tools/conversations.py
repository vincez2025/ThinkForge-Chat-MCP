"""Conversation operations tools."""

from typing import Any

from . import register_tool_in_category


@register_tool_in_category("conversations", tier="free")
async def update_conversation_title(
    conversation_id: str,
    new_title: str
) -> dict[str, Any]:
    """
    Update conversation title.
    
    Args:
        conversation_id: Conversation UUID
        new_title: New title
    
    Returns:
        {success: true}
    """
    chrome_bridge = update_conversation_title._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "UPDATE_TITLE",
        {
            "conversationId": conversation_id,
            "newTitle": new_title
        }
    )
    
    return response.get("result", {})


@register_tool_in_category("conversations", tier="free")
async def get_qa_pairs(conversation_id: str) -> list[dict[str, Any]]:
    """
    Get Q&A pairs for conversation.
    
    Args:
        conversation_id: Conversation UUID
    
    Returns:
        [{question, answer, index}, ...]
    """
    chrome_bridge = get_qa_pairs._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "GET_QA_PAIRS",
        {"conversationId": conversation_id}
    )
    
    return response.get("result", [])
