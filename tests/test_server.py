"""Starts the real command and talks MCP to it over stdio. No mocks."""
import json
import subprocess
import sys

import pytest


@pytest.fixture()
def server(tmp_path, monkeypatch):
    monkeypatch.setenv("MNEMOSYNE_DATA_DIR", str(tmp_path / "data"))
    monkeypatch.setenv("MNEMOSYNE_HOME", str(tmp_path))
    proc = subprocess.Popen(
        [sys.executable, "-m", "witchcraft_mnemosyne.cli"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        text=True, encoding="utf-8", bufsize=1,
    )
    yield proc
    proc.kill()
    proc.wait()


def call(proc, method, params=None, msg_id=1):
    proc.stdin.write(json.dumps({"jsonrpc": "2.0", "id": msg_id, "method": method, "params": params or {}}) + "\n")
    proc.stdin.flush()
    for line in proc.stdout:
        reply = json.loads(line)
        if reply.get("id") == msg_id:
            return reply["result"]
    raise AssertionError("server closed without answering")


def test_remembers_and_recalls(server):
    call(server, "initialize", {
        "protocolVersion": "2024-11-05", "capabilities": {},
        "clientInfo": {"name": "test", "version": "0"},
    })
    server.stdin.write('{"jsonrpc":"2.0","method":"notifications/initialized"}\n')
    server.stdin.flush()

    names = {t["name"] for t in call(server, "tools/list", msg_id=2)["tools"]}
    remember = next(n for n in names if n.endswith("remember"))
    recall = next(n for n in names if n.endswith("recall"))

    call(server, "tools/call", {"name": remember, "arguments": {"content": "The office plant is called Basil."}}, 3)
    found = call(server, "tools/call", {"name": recall, "arguments": {"query": "office plant"}}, 4)
    assert "Basil" in json.dumps(found)
