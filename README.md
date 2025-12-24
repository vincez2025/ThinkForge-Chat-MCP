# 🔥 Think Forge MCP Server

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MCP Compatible](https://img.shields.io/badge/MCP-Compatible-green.svg)](https://modelcontextprotocol.io)

**Give your AI assistants a universal memory across all chat platforms**

[Installation](#installation) • [Features](#features) • [Documentation](#documentation) • [Self-Hosting](#self-hosting)

</div>

---

## What is This?

Think Forge MCP Server connects [MCP-compatible AI assistants](https://modelcontextprotocol.io) (Claude Desktop, Cline, Continue, etc.) to the [Think Forge Chat](https://chromewebstore.google.com/detail/think-forge-chat) browser extension, enabling AI to:

- 🔍 **Search** across conversations from ChatGPT, Claude, Gemini, Copilot, and 6+ other platforms
- 🧠 **Recall** context from past discussions on any topic
- 🏷️ **Tag** and organize conversations across platforms
- 📁 **Manage** folders and projects from conversational commands
- 💡 **Analyze** patterns in your AI usage (Premium)

### How It Works
```
┌─────────────────────┐
│   Claude Desktop    │  "What did I discuss about Python last week?"
│   (or other MCP     │
│    compatible AI)   │
└──────────┬──────────┘
           │ MCP Protocol
┌──────────▼──────────┐
│  Think Forge MCP    │  Translates AI requests
│      Server         │
└──────────┬──────────┘
           │ Chrome Native Messaging
┌──────────▼──────────┐
│  Think Forge Chat   │  Accesses your conversation data
│   Extension (1.0.2+)│  from all AI platforms
└─────────────────────┘
```

---

## Features

### 🆓 Free Features

**Search & Discovery**
- Search conversations across all 10 supported platforms
- Find chats by tags, platform, or date range
- Recall context about specific topics from past discussions

**Organization**
- Tag conversations from AI chat
- Create and manage folders
- Organize conversations with natural language commands

**Memory**
- Get summaries of past conversations
- Retrieve Q&A pairs from specific chats
- Access recent conversation history

### ✨ Premium Features

*Requires [Think Forge Premium](https://www.thinkforge.app/pricing) subscription ($9/month)*

**AI-Powered Organization**
- Let AI build your folder structure based on conversation analysis
- Automatically organize conversations by topic, platform, or date
- Clone project structures with one command

**Advanced Analytics**
- Detect patterns in your AI conversations
- Generate insights across platforms
- Track usage statistics and trends

**Why Premium?**  
These features use cloud AI infrastructure to analyze your conversations and generate intelligent suggestions. The compute costs make them unsustainable to offer for free. [Self-hosting guide available](#self-hosting) if you prefer to run your own infrastructure.

---

## Supported AI Platforms

Conversations from these platforms are searchable and organizable:

| Platform | URL | Notes |
|----------|-----|-------|
| ChatGPT | chat.openai.com | Full support with branching |
| Claude | claude.ai | Streaming support |
| Google Gemini | gemini.google.com | Multi-turn tracking |
| Microsoft Copilot | copilot.microsoft.com | Citation support |
| Perplexity AI | perplexity.ai | Research focus |
| Poe | poe.com | Multi-bot support |
| Character.AI | character.ai | Role-play context |
| Mistral AI | chat.mistral.ai | Code generation |
| Grok | grok.x.ai | X integration |
| NotebookLM | notebooklm.google.com | Research notes |

---

## Installation

### Prerequisites

1. **Chrome-based Browser** (Chrome, Edge, Brave, Arc)
2. **[Think Forge Chat Extension](https://chromewebstore.google.com/detail/think-forge-chat)** (v1.0.2+)
3. **Python 3.8+**

### Quick Start

**1. Install the MCP Server**
```bash
pip install thinkforge-mcp
```

Or with pipx (recommended for isolated environment):
```bash
pipx install thinkforge-mcp
```

**2. Register Native Messaging Host**

The installer automatically registers the native messaging manifest:
```bash
thinkforge-mcp --install
```

**3. Configure Your MCP Client**

For **Claude Desktop**, add to `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS) or `%APPDATA%\Claude\claude_desktop_config.json` (Windows):
```json
{
  "mcpServers": {
    "thinkforge": {
      "command": "thinkforge-mcp"
    }
  }
}
```

For **other MCP clients**, see [their configuration docs](https://modelcontextprotocol.io/clients).

**4. Enable MCP in Extension**

1. Open Think Forge Chat extension
2. Go to **Settings → MCP**
3. Enable "MCP Server Connection"
4. Verify status shows "Connected ✓"

**5. Test the Connection**

In Claude Desktop (or your MCP client):
```
You: Test my Think Forge connection
Claude: [Uses search_conversations tool]
Claude: ✓ Connected! I found 42 conversations across 5 platforms.
```

---

## Available Tools

### Search & Retrieval

- **`search_conversations`** - Search by text, tags, platform, or date
- **`get_conversation`** - Get full details of specific conversation
- **`get_recent_conversations`** - Retrieve recent chats with optional filters
- **`recall_context`** - Get context about a topic from past discussions

### Organization

- **`add_tag`** / **`remove_tag`** - Tag management
- **`create_folder`** / **`move_to_folder`** - Folder operations
- **`list_projects`** / **`switch_project`** - Project management

### Memory & Analytics

- **`get_conversation_summary`** - High-level conversation overview
- **`get_activity_summary`** - Usage statistics over time
- **`get_all_tags`** - List all tags with usage counts

### Premium Tools 🔒

- **`build_folder_structure`** - AI generates organized folder hierarchy
- **`auto_organize`** - Automatically sort conversations by topic/platform/date
- **`analyze_patterns`** - Detect trends and patterns in conversations
- **`clone_project`** - Duplicate project structure

See [full tool reference](docs/tools-reference.md) for detailed parameters and examples.

---

## Usage Examples

### Basic Memory Recall
```
User: What did I learn about FastAPI last month?

AI uses: recall_context(topic="FastAPI", max_conversations=10)

AI: Based on your conversations in ChatGPT and Claude, you explored:
- Setting up async routes with dependency injection
- Authentication using JWT tokens
- Database integration with SQLAlchemy
- Deployment strategies on AWS Lambda

Related conversations: [links to 4 chats]
```

### Organization
```
User: Tag all my Python conversations from this week with "learning"

AI uses: search_conversations(tags=["python"], dateRange=thisWeek)
         bulk_tag_conversations(ids=[...], tags=["learning"])

AI: ✓ Tagged 7 Python conversations with "learning"
```

### AI-Powered Structure (Premium)
```
User: I just started a new project for learning web development. 
      Can you organize my conversations into a good folder structure?

AI uses: build_folder_structure(project="Web Dev Learning", 
         folders=[
           {name: "Frontend Basics", tags: ["html", "css", "javascript"]},
           {name: "React Learning", tags: ["react", "components"]},
           {name: "Backend", tags: ["nodejs", "api", "database"]},
           {name: "Deployment", tags: ["hosting", "production"]}
         ])

AI: ✓ Created 4 folders and organized 23 conversations
```

---

## Configuration

### Extension Settings

Configure MCP behavior in **Think Forge Extension → Settings → MCP**:

- **Enable/Disable** MCP connection
- **Permissions** - Control which operations are allowed
- **Rate Limiting** - Prevent overwhelming the extension
- **Activity Logging** - Debug connection issues

### Environment Variables
```bash
# Enable verbose logging
export THINKFORGE_MCP_DEBUG=true

# Specify Chrome profile (for multi-profile setups)
export THINKFORGE_CHROME_PROFILE="Profile 1"
```

---

## Self-Hosting

Want to run premium features without a subscription? You can fork this repo and implement your own backend.

### Replacing Premium Features

**1. Fork the repository**
```bash
git clone https://github.com/yourusername/thinkforge-mcp.git
cd thinkforge-mcp
```

**2. Implement your own organization logic**
```python
# src/thinkforge_mcp/custom_backend.py

async def build_folder_structure(project_id: str, conversations: list) -> dict:
    """
    Your implementation using OpenAI, Anthropic, or any AI API
    No Think Forge backend required
    """
    # Use your preferred AI API
    response = await openai_client.chat.completions.create(
        model="gpt-4",
        messages=[{
            "role": "system",
            "content": "Analyze these conversations and suggest folders..."
        }]
    )
    
    # Return structured folder hierarchy
    return parse_folder_structure(response)
```

**3. Update tool registration**
```python
# src/thinkforge_mcp/tools/organization.py

from custom_backend import build_folder_structure as custom_build

@server.tool()
async def build_folder_structure(project_id: str, folders: list):
    # Use your implementation instead of Think Forge API
    return await custom_build(project_id, folders)
```

**4. Install your fork**
```bash
pip install -e .
```

See [docs/self-hosting.md](docs/self-hosting.md) for complete guide including:
- Alternative AI backends (OpenAI, local LLMs, etc.)
- Custom organization strategies
- Removing subscription validation

We welcome pull requests for alternative backend implementations!

---

## Documentation

- **[Installation Guide](docs/installation.md)** - Detailed setup instructions
- **[Tool Reference](docs/tools-reference.md)** - Complete API documentation
- **[Architecture](docs/architecture.md)** - How it works under the hood
- **[Self-Hosting Guide](docs/self-hosting.md)** - Run your own infrastructure
- **[Troubleshooting](docs/troubleshooting.md)** - Common issues and solutions

---

## Contributing

We welcome contributions! Areas where we'd love help:

- 🔧 **New Tools** - Add capabilities for different use cases
- 🌐 **Alternative Backends** - Implement self-hosted AI organization
- 📝 **Documentation** - Improve guides and examples
- 🐛 **Bug Fixes** - Fix issues and improve reliability
- 🧪 **Tests** - Expand test coverage

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## Architecture
```
┌─────────────────────────────────────────────────────────┐
│  AI Client (Claude Desktop, Cline, etc.)                │
└────────────────────┬────────────────────────────────────┘
                     │ MCP Protocol (JSON-RPC over stdio)
┌────────────────────▼────────────────────────────────────┐
│  Think Forge MCP Server (Python)                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  Tool        │  │  Chrome      │  │  Subscription│  │
│  │  Registry    │  │  Bridge      │  │  Validator   │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │ Chrome Native Messaging (stdio)
┌────────────────────▼────────────────────────────────────┐
│  Think Forge Chat Extension (JavaScript)                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  MCP         │  │  Conversation│  │  Tag         │  │
│  │  Interface   │  │  Manager     │  │  Manager     │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ├─ Chrome Local Storage (offline-first)
                     └─ Supabase (optional cloud sync)
```

See [docs/architecture.md](docs/architecture.md) for detailed technical overview.

---

## Troubleshooting

### Connection Issues

**"MCP Server not connecting"**

1. Verify extension is installed and enabled
2. Check MCP is enabled in extension settings
3. Ensure native messaging host is registered:
```bash
   thinkforge-mcp --verify
```
4. Restart browser after installation

**"Permission Denied" errors**

- Check extension MCP permissions in Settings → MCP
- Ensure operation is enabled (e.g., folder creation)

**Version Mismatch**

- Update extension: Check Chrome Web Store for updates
- Update server: `pip install --upgrade thinkforge-mcp`

See [full troubleshooting guide](docs/troubleshooting.md) for more issues and solutions.

---

## Business Model

This MCP server is **MIT licensed open source**. We make money by:

1. **Think Forge Premium** - Subscription for cloud-powered AI features
2. **Cloud Infrastructure** - Hosting AI analysis and cross-device sync

You can self-host everything if you prefer. We welcome forks and alternative implementations.

**Why This Model?**
- Keeps basic features free forever
- Funds continued development
- Supports expensive AI compute for premium features
- Aligns incentives: we improve product, you get better features

---

## Roadmap

**v1.1** (Q1 2025)
- [ ] Enhanced pattern detection
- [ ] Conversation similarity matching
- [ ] Export/import project snapshots

**v1.2** (Q2 2025)
- [ ] Persona integration
- [ ] Template system access
- [ ] Bulk operations

**v2.0** (Q3 2025)
- [ ] Plugin architecture for custom tools
- [ ] Real-time sync notifications
- [ ] Advanced analytics dashboard

See [full roadmap](https://github.com/yourusername/thinkforge-mcp/issues) in GitHub Issues.

---

## FAQ

**Q: Do I need a Think Forge account?**  
A: No - basic features work without an account. Premium features require subscription.

**Q: Is my data sent to Think Forge servers?**  
A: Only if you enable cloud sync in the extension. MCP server runs entirely locally.

**Q: Can I use this with GitHub Copilot / ChatGPT plugins?**  
A: No - this requires MCP protocol support (Claude Desktop, Cline, Continue, etc.)

**Q: What happens if I uninstall the extension?**  
A: MCP server will show connection errors. No data is lost - reinstall extension to reconnect.

**Q: Can I contribute new tools?**  
A: Yes! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## License

MIT License - see [LICENSE](LICENSE) file for details.

Think Forge cloud service is a commercial offering. Self-hosting this code is free under MIT license.

---

## Links

- **Website**: [thinkforge.app](https://www.thinkforge.app)
- **Extension**: [Chrome Web Store](https://chromewebstore.google.com/detail/think-forge-chat)
- **Documentation**: [docs.thinkforge.app](https://docs.thinkforge.app)
- **Support**: support@thinkforge.app
- **Twitter**: [@ThinkForgeApp](https://twitter.com/ThinkForgeApp)

---

<div align="center">

**Built with ❤️ for the AI community**

[⭐ Star this repo](https://github.com/yourusername/thinkforge-mcp) if you find it useful!

</div>
