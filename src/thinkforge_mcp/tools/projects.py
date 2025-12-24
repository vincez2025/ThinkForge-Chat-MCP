"""Project management tools."""

from typing import Any, Optional

from . import register_tool_in_category


@register_tool_in_category("projects", tier="free")
async def list_projects() -> list[dict[str, Any]]:
    """
    Get all projects.
    
    Returns:
        Project objects
    """
    chrome_bridge = list_projects._chrome_bridge
    
    response = await chrome_bridge.send_command("GET_PROJECTS", {})
    
    return response.get("result", [])


@register_tool_in_category("projects", tier="free")
async def get_active_project() -> dict[str, Any]:
    """
    Get currently active project.
    
    Returns:
        Active project
    """
    chrome_bridge = get_active_project._chrome_bridge
    
    response = await chrome_bridge.send_command("GET_ACTIVE_PROJECT", {})
    
    return response.get("result", {})


@register_tool_in_category("projects", tier="free")
async def switch_project(project_id: str) -> dict[str, Any]:
    """
    Switch to different project.
    
    Args:
        project_id: Project UUID
    
    Returns:
        {success: true, project}
    """
    chrome_bridge = switch_project._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "SWITCH_PROJECT",
        {"projectId": project_id}
    )
    
    return response.get("result", {})


@register_tool_in_category("projects", tier="free")
async def get_project_structure(project_id: Optional[str] = None) -> dict[str, Any]:
    """
    Get project structure (folders + conversation counts).
    
    Args:
        project_id: Optional (uses active if null)
    
    Returns:
        {project, folders[], stats}
    """
    chrome_bridge = get_project_structure._chrome_bridge
    
    response = await chrome_bridge.send_command(
        "GET_PROJECT_STRUCTURE",
        {"projectId": project_id}
    )
    
    return response.get("result", {})
