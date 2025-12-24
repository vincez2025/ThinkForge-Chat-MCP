"""AI-powered organization tools (Premium)."""

from typing import Any

from . import register_tool_in_category


@register_tool_in_category("aiOrganization", tier="premium")
async def build_folder_structure(
    project_id: str,
    folders: list[dict[str, Any]]
) -> dict[str, Any]:
    """
    Create folder hierarchy in project.
    
    Args:
        project_id: Target project UUID
        folders: [{"name": "str", "description": "str", "tags": []}]
    
    Returns:
        {
            "created_folders": [{id, name}],
            "auto_assigned_count": int
        }
    """
    chrome_bridge = build_folder_structure._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "BUILD_FOLDER_STRUCTURE",
        {
            "projectId": project_id,
            "suggestedFolders": folders
        }
    )
    
    return response.get("result", {})


@register_tool_in_category("aiOrganization", tier="premium")
async def auto_organize(
    project_id: str,
    strategy: str = "by-topic"
) -> dict[str, Any]:
    """
    Auto-organize conversations into folders.
    
    Args:
        project_id: Project UUID
        strategy: "by-topic", "by-platform", "by-date"
    
    Returns:
        {success: true, organized: {folderId: count}}
    """
    chrome_bridge = auto_organize._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "AUTO_ORGANIZE",
        {
            "projectId": project_id,
            "strategy": strategy
        }
    )
    
    return response.get("result", {})


@register_tool_in_category("aiOrganization", tier="premium")
async def suggest_folder_structure(project_id: str) -> dict[str, Any]:
    """
    Suggest folder structure based on existing conversations.
    
    Args:
        project_id: Project UUID
    
    Returns:
        {suggestions: [{name, description, matchingTags[]}]}
    """
    chrome_bridge = suggest_folder_structure._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "SUGGEST_FOLDER_STRUCTURE",
        {"projectId": project_id}
    )
    
    return response.get("result", {})
