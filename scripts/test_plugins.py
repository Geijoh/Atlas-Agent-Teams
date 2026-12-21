"""Integration check with a fresh Codex home. No model call or user credentials."""

import json
import os
import subprocess
import sys
from tempfile import TemporaryDirectory

from codex import MARKET, ROOT


def run(home):
    env = dict(os.environ, HOME=home, CODEX_HOME=home)

    def command(*args):
        subprocess.run(args, cwd=ROOT, env=env, check=True, stdout=subprocess.DEVNULL)

    command("codex", "plugin", "marketplace", "add", ROOT)
    command(sys.executable, "scripts/codex.py", "agents", "all")
    catalog = json.loads(MARKET.read_text())
    expected = set()
    for item in catalog["plugins"]:
        name = item["name"]
        command("codex", "plugin", "add", name + "@" + catalog["name"])
        for skill in (ROOT / item["source"]["path"]).glob("skills/*/SKILL.md"):
            expected.add(f"{name}:{skill.parent.name}")

    with subprocess.Popen(
        ["codex", "app-server"],
        env=env,
        cwd=ROOT,
        text=True,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    ) as server:

        def call(method, params):
            request = {"jsonrpc": "2.0", "method": method, "params": params}
            if method != "initialized":
                request["id"] = 1
            print(json.dumps(request), file=server.stdin, flush=True)
            if "id" in request:
                for line in server.stdout:
                    response = json.loads(line)
                    if response.get("id") == 1:
                        if "error" in response:
                            raise RuntimeError(response["error"])
                        return response["result"]
                raise RuntimeError("Codex disconnected")

        try:
            call(
                "initialize",
                {
                    "clientInfo": {"name": "atlas_test", "version": "1"},
                    "capabilities": {"experimentalApi": True},
                },
            )
            call("initialized", {})
            data = call("skills/list", {"cwds": [str(ROOT)], "forceReload": True})["data"][0]
            actual = {
                s["name"] for s in data["skills"] if s["enabled"] and s["name"].startswith("atlas-")
            }
            if actual != expected or data.get("errors"):
                raise RuntimeError((expected - actual, actual - expected, data.get("errors")))
            for item in catalog["plugins"]:
                plugin = call(
                    "plugin/read", {"marketplacePath": str(MARKET), "pluginName": item["name"]}
                )["plugin"]
                if not plugin["summary"]["enabled"] or plugin["mcpServers"] or not plugin["hooks"]:
                    raise RuntimeError(
                        (
                            item["name"],
                            plugin["summary"]["enabled"],
                            plugin["mcpServers"],
                            plugin["hooks"],
                        )
                    )
        finally:
            server.stdin.close()
            try:
                server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.kill()
    print(f"Verified {len(catalog['plugins'])} plugins, {len(expected)} skills and bundled hooks")


if __name__ == "__main__":
    with TemporaryDirectory() as home:
        run(home)
