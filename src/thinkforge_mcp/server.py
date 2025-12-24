"""MCP Server implementation."""

import logging
from typing import Any

from mcp.server import Server
from mcp.server.stdio import stdio_server

from .chrome_bridge import ChromeBridge
from .subscription import SubscriptionManager
from .tools import register_all_tools

logger = logging.getLogger(__name__)


class ThinkForgeServer:
    """Think Forge MCP Server."""
    
    def __init__(self, debug: bool = False):
        self.debug = debug
        self.server = Server("thinkforge")
        self.chrome_bridge = ChromeBridge()
        self.subscription_manager = SubscriptionManager()
        self.enabled_categories: list[str] = []
        self.user_tier: str = "free"
        
        self._setup_logging()
        self._setup_handlers()
    
    def _setup_logging(self) -> None:
        """Configure logging."""
        level = logging.DEBUG if self.debug else logging.INFO
        logging.basicConfig(
            level=level,
            format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
    
    def _setup_handlers(self) -> None:
        """Setup MCP server handlers."""
        
        @self.server.list_tools()
        async def list_tools() -> list[dict[str, Any]]:
            """List available tools based on user's tier and enabled categories."""
            return self.server.list_registered_tools()
        
        @self.server.call_tool()
        async def call_tool(name: str, arguments: dict[str, Any]) -> Any:
            """Execute a tool."""
            logger.info(f"Tool called: {name}")
            
            # Tool execution is handled by registered tool functions
            # This is just for logging/monitoring
            return await self.server.execute_tool(name, arguments)
    
    async def initialize(self, extension_auth: dict[str, Any]) -> dict[str, Any]:
        """Initialize server with extension capabilities."""
        logger.info("Initializing Think Forge MCP Server")
        
        # Connect to Chrome extension
        await self.chrome_bridge.connect()
        
        # Perform handshake
        handshake = await self.chrome_bridge.handshake(extension_auth)
        
        # Store enabled categories
        self.enabled_categories = handshake.get("enabledCategories", [])
        
        # Validate subscription
        user_id = extension_auth.get("userId")
        auth_token = extension_auth.get("authToken")
        
        if user_id and auth_token:
            self.user_tier = await self.subscription_manager.get_tier(
                user_id, auth_token
            )
        else:
            self.user_tier = "free"
        
        logger.info(f"User tier: {self.user_tier}")
        logger.info(f"Enabled categories: {self.enabled_categories}")
        
        # Register tools based on tier and enabled categories
        tools = register_all_tools(
            server=self.server,
            chrome_bridge=self.chrome_bridge,
            enabled_categories=self.enabled_categories,
            user_tier=self.user_tier
        )
        
        return {
            "tier": self.user_tier,
            "availableTools": [tool.__name__ for tool in tools],
            "serverVersion": "1.0.0"
        }
    
    async def run(self) -> None:
        """Run the MCP server."""
        logger.info("Starting Think Forge MCP Server")
        
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                self.server.create_initialization_options()
            )


def create_server(debug: bool = False) -> ThinkForgeServer:
    """Create and configure MCP server instance."""
    return ThinkForgeServer(debug=debug)
