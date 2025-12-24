# Think Forge MCP Server

Model Context Protocol (MCP) server for Think Forge Chat extension, enabling AI assistants to access conversation history across all supported AI platforms.

## Features

- 🔍 **Universal Search** - Search conversations across ChatGPT, Claude, Gemini, and more
- 🧠 **Persistent Memory** - AI assistants remember context from all your conversations
- 🏷️ **Smart Organization** - Tag, folder, and project management
- 🤖 **AI-Powered Organization** - Let AI help structure your conversation library (Premium)
- 🔒 **Local-First** - All data stays on your machine

## Installation

```bash
# Via pip (recommended)
pip install thinkforge-mcp

# Via pipx (isolated environment)
pipx install thinkforge-mcp
```

## Quick Start

1. **Install the Think Forge Chat extension** in Chrome/Edge/Brave

2. **Install the MCP server**:
   ```bash
   pip install thinkforge-mcp
   thinkforge-mcp --install
   ```

3. **Configure your MCP client** (e.g., Claude Desktop):
   ```json
   {
     "mcpServers": {
       "thinkforge": {
         "command": "thinkforge-mcp"
       }
     }
   }
   ```

4. **Enable MCP in extension**:
   - Open Think Forge extension
   - Go to Settings → MCP
   - Enable "MCP Server Connection"

## Usage

Once configured, your AI assistant can:

```
# Search conversations
"Find all my Python debugging conversations"

# Recall context
"What did I learn about React hooks?"

# Organize conversations
"Tag my last 5 conversations about machine learning"

# Get insights (Premium)
"Analyze patterns in my coding questions"
```

## Free vs Premium

### Free Tier
- Search conversations
- Basic memory recall
- Tag management
- Folder organization (manual)

### Premium Tier
- AI-powered folder organization
- Advanced analytics
- Cross-project insights
- Unlimited operations

[Upgrade to Premium](https://thinkforge.app/upgrade)

## Documentation

- [Installation Guide](docs/installation.md)
- [Tools Reference](docs/tools-reference.md)
- [Examples](docs/examples.md)
- [Troubleshooting](docs/troubleshooting.md)

## Requirements

- Python 3.8+
- Chrome/Edge/Brave browser
- Think Forge Chat extension v1.0.2+

## Development

```bash
# Clone repository
git clone https://github.com/vincez2025/think-forge-chat-mcp.git
cd think-forge-chat-mcp

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest
```

## Architecture

```
AI Client (Claude Desktop)
    ↓ MCP Protocol
Think Forge MCP Server
    ↓ Chrome Native Messaging
Think Forge Extension
    ↓
Chrome Local Storage / Supabase
```

## License

MIT License - see [LICENSE](LICENSE) file

## Support

- 📧 Email: support@thinkforge.app
- 💬 Discord: [Join our community](https://discord.gg/thinkforge)
- 🐛 Issues: [GitHub Issues](https://github.com/vincez2025/think-forge-chat-mcp/issues)

## Contributing

Contributions welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.
