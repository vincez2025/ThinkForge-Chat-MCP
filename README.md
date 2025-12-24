# 🔥 Think Forge MCP Server

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MCP Compatible](https://img.shields.io/badge/MCP-Compatible-green.svg)](https://modelcontextprotocol.io)

**Give your AI assistants universal memory across all chat platforms**

[Installation](#installation) • [Features](#features) • [Documentation](#documentation) • [Self-Hosting](#self-hosting)

</div>

---

## What is This?

Think Forge MCP Server connects [MCP-compatible AI assistants](https://modelcontextprotocol.io) (Claude Desktop, Cline, Continue, etc.) to the [Think Forge Chat](https://chromewebstore.google.com/detail/think-forge-chat) browser extension, enabling AI to:

- 🔍 **Search** across conversations from ChatGPT, Claude, Gemini, Copilot, and 6+ other platforms
- 🧠 **Recall** context from past discussions on any topic
- 🏷️ **Tag** and organize conversations across platforms
- 📁 **Manage** folders and projects from conversational commands
- 💡 **Analyze** patterns and generate insights from your AI usage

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

## Premium Feature

**This MCP server requires a [Think Forge Premium](https://www.thinkforge.app/pricing) subscription** ($9/month with 14-day free trial).

The free version of Think Forge Chat includes **Q&A navigation** in the browser. All other features—including MCP access, tagging, folders, search, and cloud sync—require a subscription.

### Why Premium?

MCP features include:
- Cloud infrastructure for search and organization
- AI-powered conversation analysis
- Cross-device sync via Supabase
- Pattern detection and insights
- Ongoing development and support

### Free Alternative: Self-Hosting

Don't want a subscription? This code is **MIT licensed**—you can fork it and build your own backend. See the [Self-Hosting Guide](#self-hosting) below.

---

## Features

All features require Think Forge Premium subscription:

### Search & Discovery
- Search conversations across all 10 supported platforms
- Find chats by tags, platform, or date range
- Recall context about specific topics from past discussions
- Get recent conversation history

### Organization
- Tag conversations from AI chat
- Create and manage folders
- Organize conversations with natural language commands
- Build projects to separate work/personal/learning

### AI-Powered Intelligence
- Let AI build your folder structure based on conversation analysis
- Automatically organize conversations by topic, platform, or date
- Clone project structures with one command
- Detect patterns in your AI conversations

### Analytics
- Generate insights across platforms
- Track usage statistics and trends
- Get summaries and activity reports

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
3. **Think Forge Premium Subscription** - [Start 14-day free trial](https://www.thinkforge.app/pricing)
4. **Python 3.8+**

### Quick Start

**1. Sign Up for Think Forge Premium**

Visit [thinkforge.app/pricing](https://www.thinkforge.app/pricing) and start your 14-day free trial.

**2. Install the MCP Server**
```bash
pip install thinkforge-mcp
```

Or with pipx (recommended for isolated environment):
```bash
pipx install thinkforge-mcp
```

**3. Register Native Messaging Host**

The installer automatically registers the native messaging manifest:
```bash
thinkforge-mcp --install
```

**4. Configure Your MCP Client**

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

**5. Enable MCP in Extension**

1. Open Think Forge Chat extension
2. Sign in with your Premium account
3. Go to **Settings → MCP**
4. Enable "MCP Server Connection"
5. Verify status shows "Connected ✓"

**6. Test the Connection**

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
- **`find_by_tag`** - Find conversations with specific tags

### Organization

- **`add_tag`** / **`remove_tag`** - Tag management
- **`bulk_tag_conversations`** - Tag multiple conversations at once
- **`create_folder`** / **`rename_folder`** - Folder operations
- **`move_to_folder`** - Organize conversations into folders
- **`list_projects`** / **`switch_project`** - Project management
- **`create_project`** - Create new project

### AI-Powered Features

- **`build_folder_structure`** - AI generates organized folder hierarchy
- **`auto_organize`** - Automatically sort conversations by topic/platform/date
- **`analyze_patterns`** - Detect trends and patterns in conversations
- **`clone_project`** - Duplicate project structure
- **`suggest_folder_structure`** - Get AI suggestions for organization

### Memory & Analytics

- **`get_conversation_summary`** - High-level conversation overview
- **`get_activity_summary`** - Usage statistics over time
- **`get_all_tags`** - List all tags with usage counts
- **`get_stats`** - Platform usage and conversation statistics
- **`get_platform_breakdown`** - See which AI platforms you use most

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

### AI-Powered Structure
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

### Pattern Analysis
```
User: What patterns do you notice in my AI usage?

AI uses: analyze_patterns(dateRange=last30Days)

AI: Over the past month, I notice:
- 60% of conversations are about Python and web development
- You tend to use ChatGPT for code generation, Claude for reviews
- Most active on Tuesday and Thursday evenings
- Common topics: async programming, database optimization, deployment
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

Want to use MCP features without a subscription? You can fork this repo and build your own backend infrastructure.

### What You'll Need to Build

**1. Authentication System**
- Replace Think Forge subscription validation
- Implement your own user authentication

**2. Storage Backend**
- Replace Supabase sync with your own database
- Or use local-only storage (no sync)

**3. AI Features (Optional)**
- Implement AI-powered organization using OpenAI, Anthropic, or local LLMs
- Or skip AI features and use manual organization only

### Getting Started with Self-Hosting

**1. Fork the repository**
```bash
git clone https://github.com/yourusername/thinkforge-mcp.git
cd thinkforge-mcp
```

**2. Remove subscription validation**
```python
# src/thinkforge_mcp/server.py

# Comment out or remove
# @server.on_initialize()
# async def validate_subscription():
#     ...

# All tools are now accessible without subscription
```

**3. Implement your own features**
```python
# src/thinkforge_mcp/custom_backend.py

async def build_folder_structure(project_id: str, conversations: list) -> dict:
    """
    Your implementation using any AI API or algorithm
    """
    # Example: Use OpenAI
    response = await openai_client.chat.completions.create(
        model="gpt-4",
        messages=[{
            "role": "system",
            "content": "Analyze these conversations and suggest folders..."
        }, {
            "role": "user", 
            "content": json.dumps(conversations)
        }]
    )
    
    return parse_folder_structure(response)
```

**4. Fork the extension (optional)**

If you want to modify the extension behavior:
```bash
git clone https://github.com/yourusername/think-forge-extension.git
cd think-forge-extension

# Remove subscription checks in background/mcpHandlers.js
# Load unpacked extension in Chrome developer mode
```

**5. Install your fork**
```bash
pip install -e .
thinkforge-mcp --install
```

See [docs/self-hosting.md](docs/self-hosting.md) for complete guide including:
- Removing all subscription checks
- Alternative storage backends (PostgreSQL, SQLite, MongoDB)
- Custom AI implementations (OpenAI, local LLMs, Ollama)
- Extension modification guide

**We welcome pull requests for alternative backend implementations!**

---

## Documentation

- **[Installation Guide](docs/installation.md)** - Detailed setup instructions
- **[Tool Reference](docs/tools-reference.md)** - Complete API documentation
- **[Architecture](docs/architecture.md)** - How it works under the hood
- **[Self-Hosting Guide](docs/self-hosting.md)** - Build your own backend
- **[Troubleshooting](docs/troubleshooting.md)** - Common issues and solutions

---

## Contributing

We welcome contributions! Areas where we'd love help:

- 🔧 **New Tools** - Add capabilities for different use cases
- 🌐 **Alternative Backends** - Implement self-hosted infrastructure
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
                     └─ Supabase (cloud sync - Premium only)
```

See [docs/architecture.md](docs/architecture.md) for detailed technical overview.

---

## Troubleshooting

### Connection Issues

**"MCP Server not connecting"**

1. Verify extension is installed and enabled
2. Ensure you're signed into Think Forge Premium account
3. Check MCP is enabled in extension settings (Settings → MCP)
4. Ensure native messaging host is registered:
```bash
   thinkforge-mcp --verify
```
5. Restart browser after installation

**"Subscription Required" errors**

- Ensure you have an active Think Forge Premium subscription
- Check subscription status in extension (Settings → Account)
- Try signing out and back in
- Start a free trial at [thinkforge.app/pricing](https://www.thinkforge.app/pricing)

**"Permission Denied" errors**

- Check extension MCP permissions in Settings → MCP
- Ensure operation is enabled (e.g., folder creation, tag management)

**Version Mismatch**

- Update extension: Check Chrome Web Store for updates
- Update server: `pip install --upgrade thinkforge-mcp`

See [full troubleshooting guide](docs/troubleshooting.md) for more issues and solutions.

---

## Business Model

This MCP server is **MIT licensed open source**. We charge for:

1. **Think Forge Premium Subscription** - Access to MCP features, tagging, folders, search, and cloud sync
2. **Cloud Infrastructure** - Supabase database, AI processing, cross-device sync

The code is free and open source. You pay for the hosted service and infrastructure.

**Why This Model?**
- Keeps the code open for inspection and modification
- Funds continued development
- Supports cloud infrastructure costs
- Gives you the freedom to self-host if you prefer

**Free tier (no MCP)**: Browser navigation in the Think Forge extension remains free forever.

---

## Roadmap

**v1.1** (Q1 2025)
- [ ] Enhanced pattern detection
- [ ] Conversation similarity matching
- [ ] Export/import project snapshots
- [ ] Template system integration

**v1.2** (Q2 2025)
- [ ] Persona integration for conversation context
- [ ] Advanced search operators
- [ ] Bulk operations UI

**v2.0** (Q3 2025)
- [ ] Plugin architecture for custom tools
- [ ] Real-time sync notifications
- [ ] Advanced analytics dashboard
- [ ] Team collaboration features

See [full roadmap](https://github.com/yourusername/thinkforge-mcp/issues) in GitHub Issues.

---

## FAQ

**Q: Do I need a Think Forge Premium subscription?**  
A: Yes, for MCP features. The free extension only includes Q&A navigation in the browser.

**Q: Is there a free trial?**  
A: Yes! 14 days free at [thinkforge.app/pricing](https://www.thinkforge.app/pricing)

**Q: Is my data sent to Think Forge servers?**  
A: Only if you enable cloud sync. MCP server runs entirely locally on your machine.

**Q: Can I use this without paying?**  
A: Yes, by forking the code and building your own backend. See [Self-Hosting Guide](#self-hosting).

**Q: Can I use this with GitHub Copilot / ChatGPT plugins?**  
A: No - this requires MCP protocol support (Claude Desktop, Cline, Continue, etc.)

**Q: What happens if my subscription expires?**  
A: MCP access stops, but your data remains in Chrome storage. Re-subscribe to regain access.

**Q: Can I contribute new tools?**  
A: Yes! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## License

MIT License - see [LICENSE](LICENSE) file for details.

**What this means:**
- ✅ You can read, modify, and redistribute this code
- ✅ You can fork it and remove subscription checks
- ✅ You can build commercial products with it
- ✅ No warranty or liability from us

Think Forge Premium is a commercial service. The subscription fee is for:
- Cloud infrastructure (Supabase, AI processing)
- Ongoing development and support
- Cross-device sync

Self-hosting the code is completely free under MIT license.

---

## Links

- **Website**: [thinkforge.app](https://www.thinkforge.app)
- **Pricing**: [thinkforge.app/pricing](https://www.thinkforge.app/pricing)
- **Extension**: [Chrome Web Store](https://chromewebstore.google.com/detail/think-forge-chat)
- **Documentation**: [docs.thinkforge.app](https://docs.thinkforge.app)
- **Support**: support@thinkforge.app
- **Twitter**: [@ThinkForgeApp](https://twitter.com/ThinkForgeApp)

---

<div align="center">

**Built with ❤️ for the AI community**

[⭐ Star this repo](https://github.com/yourusername/thinkforge-mcp) • [Start Free Trial](https://www.thinkforge.app/pricing)

</div>
