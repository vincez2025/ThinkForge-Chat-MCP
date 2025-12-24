"""Entry point for Think Forge MCP Server."""

import argparse
import asyncio
import sys
from pathlib import Path

from . import __version__
from .server import create_server


def main() -> int:
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Think Forge MCP Server - Universal AI memory"
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"thinkforge-mcp {__version__}"
    )
    parser.add_argument(
        "--install",
        action="store_true",
        help="Install native messaging host"
    )
    parser.add_argument(
        "--uninstall",
        action="store_true",
        help="Uninstall native messaging host"
    )
    parser.add_argument(
        "--test",
        action="store_true",
        help="Test connection to extension"
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug logging"
    )
    
    args = parser.parse_args()
    
    if args.install:
        from .installer import install_native_host
        return install_native_host()
    
    if args.uninstall:
        from .installer import uninstall_native_host
        return uninstall_native_host()
    
    if args.test:
        from .test_connection import test_connection
        return asyncio.run(test_connection())
    
    # Run MCP server
    try:
        server = create_server(debug=args.debug)
        asyncio.run(server.run())
        return 0
    except KeyboardInterrupt:
        print("\nShutting down gracefully...", file=sys.stderr)
        return 0
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
