# Witchcraft AI Mnemosyne

**Local long-term memory for AI agents.** One SQLite file. No cloud, no API keys, no
embedding model, no telemetry.

An MCP server your assistant can call: `remember`, `recall`, `update`, `forget`,
knowledge-graph facts, canonical self-facts, scratchpad, consolidation, export/import
(30 tools).

```bash
pip install git+https://github.com/jurrigggg/witchcraft-mnemosyne
witchcraft-mnemosyne            # MCP over stdio (Claude Desktop, Codex, Cursor, Claude Code)
witchcraft-mnemosyne --transport streamable-http --port 8080   # remote / team endpoint
```

## Connect it to Claude

Claude Code:

```bash
claude mcp add mnemosyne -- witchcraft-mnemosyne
```

Claude Desktop, in `claude_desktop_config.json`:

```json
{ "mcpServers": { "mnemosyne": { "command": "witchcraft-mnemosyne" } } }
```

Restart the app, then ask Claude to remember something.

## Why this exists

Every assistant forgets. Context windows roll over, sessions reset, and the user
re-explains the same preferences, decisions and corrections every week. Retrieval is not
memory: memory strengthens what matters, fades what does not, and can be corrected.

Mnemosyne ranks recall on keyword match, full-text search, importance and recency, and
returns the component scores with every hit — so a memory can be explained, and a wrong
memory can be found and fixed instead of silently resurfacing.

## Where your data lives

`MNEMOSYNE_DATA_DIR` (default `~/.mnemosyne/data`). One file: `mnemosyne.db`.
Copy the folder to back up, delete it to forget everything. Nothing leaves the machine:
the server opens no outbound connections with the default configuration.

## Built on

The MIT-licensed [mnemosyne-memory](https://github.com/mnemosyne-oss/mnemosyne) engine,
Copyright (c) 2026 Abdias J and contributors. This package adds a stable console entry
point, packaging and support. See `NOTICE`.

## Status

Version 0.1.0, new. The wrapper is small on purpose: the memory engine is the upstream project, and fixes that
belong there are offered there.

## Support

Open an issue here, or write to hecate@witch.codes.
