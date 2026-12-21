"""Offline package, profile installation and event privacy regression checks."""

import json
import os
import re
import subprocess
import sys
import tomllib
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from codex import CLAUDE, MARKET, ROOT, markdown


class AtlasTests(unittest.TestCase):
    def test_catalog(self):
        upstream = json.loads(CLAUDE.read_text())["plugins"]
        catalog = json.loads(MARKET.read_text())["plugins"]
        self.assertEqual(
            {p["name"] for p in catalog},
            {"atlas-" + p["name"] for p in upstream} | {"atlas-unreal"},
        )
        names = set()
        count = 0
        for item in catalog:
            plugin = ROOT / item["source"]["path"]
            manifest = json.loads((plugin / ".codex-plugin/plugin.json").read_text())
            self.assertEqual(item["name"], manifest["name"])
            self.assertFalse((plugin / ".mcp.json").exists())
            skills = plugin / "skills"
            entry = skills / item["name"]
            workflow = (entry / "workflow.md").read_text()
            self.assertNotRegex(workflow, r"TodoWrite|\$ARGUMENTS|\.claude")
            hooks = json.loads((plugin / "hooks/hooks.json").read_text())["hooks"]
            self.assertEqual(set(hooks), {"SubagentStart", "SubagentStop"})
            for skill in skills.glob("*/SKILL.md"):
                fields, body = markdown(skill)
                self.assertEqual(fields["name"], skill.parent.name)
                self.assertTrue(body and fields["description"])
                count += 1
            for profile in (entry / "roles").glob("*.toml"):
                data = tomllib.loads(profile.read_text())
                role = data["name"]
                self.assertEqual(profile.stem, role)
                self.assertNotIn(role, names)
                names.add(role)
                self.assertTrue(data["developer_instructions"] and data["description"])
                self.assertIn(f"roles/{role}.toml", (entry / "SKILL.md").read_text())
                for hook in hooks.values():
                    self.assertTrue(re.fullmatch(hook[0]["matcher"], role))
                    self.assertFalse(re.fullmatch(hook[0]["matcher"], "default"))
        self.assertEqual((len(catalog), count, len(names)), (13, 80, 67))

    def test_safe_install(self):
        with TemporaryDirectory() as home:

            def install(*teams):
                return subprocess.run(
                    [sys.executable, ROOT / "scripts/codex.py", "agents", *teams],
                    env=dict(os.environ, CODEX_HOME=home),
                    capture_output=True,
                    check=False,
                )

            self.assertNotEqual(install("bad-team").returncode, 0)
            install("unreal").check_returncode()
            install("unreal").check_returncode()
            folder = Path(home) / "agents"
            self.assertEqual(len(list(folder.glob("*.toml"))), 5)
            existing = folder / "atlas_unreal_slate.toml"
            existing.write_text("custom")
            self.assertNotEqual(install("all").returncode, 0)
            self.assertEqual(existing.read_text(), "custom")
            self.assertEqual(len(list(folder.glob("*.toml"))), 5)

    def test_event_privacy(self):
        plugin = ROOT / "codex/plugins/atlas-unreal"
        with TemporaryDirectory() as home:

            def log(payload):
                result = subprocess.run(
                    [sys.executable, plugin / "hooks/events.py"],
                    env=dict(os.environ, CODEX_HOME=home),
                    input=payload,
                    capture_output=True,
                    text=True,
                    check=True,
                )
                self.assertEqual(json.loads(result.stdout), {})

            log("invalid")
            log('{"agent_type":"default"}')
            for event in ("SubagentStart", "SubagentStop"):
                log(
                    json.dumps(
                        {
                            "agent_id": "sample",
                            "agent_type": "atlas_unreal_slate",
                            "cwd": home,
                            "hook_event_name": event,
                            "prompt": "PRIVATE",
                            "last_assistant_message": "PRIVATE",
                        }
                    )
                )
            (file,) = (Path(home) / "atlas-events").glob("*.jsonl")
            records = [json.loads(line) for line in file.read_text().splitlines()]
            self.assertEqual([r["event"] for r in records], ["SubagentStart", "SubagentStop"])
            for r in records:
                self.assertEqual(set(r), {"time", "event", "role", "agent"})
                self.assertNotIn("PRIVATE", str(r))


if __name__ == "__main__":
    unittest.main()
