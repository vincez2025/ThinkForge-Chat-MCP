"""Folder management tools."""

from typing import Any, Optional

from . import register_tool_in_category


@register_tool_in_category("folders", tier="free")
async def create_folder(name: str, project_id: Optional[str] = None) -> dict[str, Any]:
    """
    Create new folder.
    
    Args:
        name: Folder name
        project_id: Optional project ID (uses active if null)
    
    Returns:
        {success: true, folder}
    """
    chrome_bridge = create_folder._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "CREATE_FOLDER",
        {
            "name": name,
            "projectId": project_id
        }
    )
    
    return response.get("result", {})


@register_tool_in_category("folders", tier="free")
async def move_to_folder(conversation_id: str, folder_id: str) -> dict[str, Any]:
    """
    Move conversation to folder.
    
    Args:
        conversation_id: Conversation UUID
        folder_id: Folder UUID
    
    Returns:
        {success: true}
    """
    chrome_bridge = move_to_folder._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "MOVE_TO_FOLDER",
        {
            "conversationId": conversation_id,
            "folderId": folder_id
        }
    )
    
    return response.get("result", {})


@register_tool_in_category("folders", tier="free")
async def get_folders(project_id: Optional[str] = None) -> list[dict[str, Any]]:
    """
    Get all folders in project.
    
    Args:
        project_id: Optional (uses active if null)
    
    Returns:
        [{id, name, conversationCount}, ...]
    """
    chrome_bridge = get_folders._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "GET_FOLDERS",
        {"projectId": project_id}
    )
    
    return response.get("result", [])
