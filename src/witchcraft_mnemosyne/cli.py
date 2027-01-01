"""Witchcraft AI Mnemosyne - command line entry point."""

import sys


def main() -> int:
    """Start the Mnemosyne MCP server (stdio by default).

    `witchcraft-mnemosyne` with no arguments serves MCP over stdio, which is
    what every desktop client expects. `--transport streamable-http` serves a
    remote endpoint for teams.
    """
    from mnemosyne.mcp_server import main as mcp_main

    mcp_main(sys.argv[1:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
