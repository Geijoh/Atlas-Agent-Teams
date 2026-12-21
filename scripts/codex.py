#!/usr/bin/env python3
"""Build portable Codex plugins and optionally register selected native role profiles."""

import argparse
import json
import os
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "codex/source"
PLUGINS = ROOT / "codex/plugins"
MARKET = ROOT / ".agents/plugins/marketplace.json"
CLAUDE = ROOT / ".claude-plugin/marketplace.json"


def dumps(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def markdown(file):
    text = file.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}, text
    header, body = text[4:].split("\n---\n", 1)
    fields = dict(line.split(": ", 1) for line in header.splitlines() if ": " in line)
    return fields, body.strip() + "\n"


def build():
    files = {}
    catalog = {
        "name": "atlas-codex",
        "interface": {"displayName": "Atlas Agent Teams"},
        "plugins": [],
    }
    teams = json.loads(CLAUDE.read_text(encoding="utf-8"))["plugins"]
    teams.append(
        {
            "name": "unreal",
            "source": "codex/source/unreal",
            "description": "UI-Foundry Unreal Engine team for Slate, rendering, assets, architecture and QA",
        }
    )
    seen = set()
    for team in teams:
        name = team["name"]
        plugin = "atlas-" + name
        base = ROOT / team["source"]
        dest = PLUGINS / plugin
        catalog["plugins"].append(
            {
                "name": plugin,
                "source": {"source": "local", "path": "./" + dest.relative_to(ROOT).as_posix()},
                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                "category": "Development",
            }
        )
        files[dest / ".codex-plugin/plugin.json"] = dumps(
            {
                "name": plugin,
                "version": "1.0.0",
                "description": team["description"],
                "skills": "./skills/",
                "hooks": "./hooks/hooks.json",
            }
        )

        def source(path, name=name, base=base):
            override = SOURCE / name / path.relative_to(base)
            return override if override.exists() else path

        for skill in base.glob("skills/*/SKILL.md"):
            text = source(skill).read_text(encoding="utf-8")
            files[dest / skill.relative_to(base)] = (
                "\n".join(line.rstrip() for line in text.splitlines()).rstrip() + "\n"
            )
        coordinator = dest / "skills" / plugin
        roles = []
        aliases = {}
        roster = []
        for agent in sorted(base.glob("agents/*.md")):
            fields, body = markdown(source(agent))
            role = "atlas_" + fields["name"].replace("-", "_")
            if not re.fullmatch(r"atlas_[a-z0-9_]+", role) or role in seen:
                raise ValueError(role)
            seen.add(role)
            aliases[fields["name"]] = role
            roles.append(role)
            desc = fields["description"]
            tools = fields.get("tools", "")
            if tools and not {"Write", "Edit"}.intersection(tools.split(", ")):
                body = "Read-only role. Do not modify files or run mutating commands.\n\n" + body
            instructions = (
                "Work only within the parent's assignment and project rules. Do not delegate. "
                "Report evidence and gaps.\n\n" + body
            )
            toml = (
                f'name = "{role}"\ndescription = {json.dumps(desc)}\n'
                + 'developer_instructions = """\n'
                + "\n".join(
                    json.dumps(line, ensure_ascii=False)[1:-1] for line in instructions.split("\n")
                )
                + '"""\n'
            )
            if tomllib.loads(toml)["developer_instructions"] != instructions:
                raise ValueError(agent)
            files[coordinator / "roles" / (role + ".toml")] = toml
            roster.append(f"- [`{role}`](roles/{role}.toml) · {desc}")
        (command,) = (p for p in base.glob("commands/*.md") if p.stem != "status")
        _, workflow = markdown(source(command))
        workflow = workflow.replace("TodoWrite", "the Codex plan").replace(
            "$ARGUMENTS", "the user's request"
        )
        for alias, role in aliases.items():
            workflow = workflow.replace(alias, role)
        workflow = workflow.replace("/vercel-gen-ui ", "$atlas-vercel-gen-ui:atlas-vercel-gen-ui ")
        files[coordinator / "workflow.md"] = workflow
        front = f"---\nname: {plugin}\ndescription: {json.dumps('Run the ' + team['description'])}\n---\n\n"
        files[coordinator / "SKILL.md"] = front + (SOURCE / "coordinator.md").read_text(
            encoding="utf-8"
        ).format(team=name, roster="\n".join(roster))
        files[dest / "skills/status/SKILL.md"] = (
            (SOURCE / "status.md")
            .read_text(encoding="utf-8")
            .format(team=name, roles=", ".join(roles))
        )
        handler = {
            "type": "command",
            "command": 'python3 "${PLUGIN_ROOT}/hooks/events.py"',
            "timeout": 5,
        }
        hook = {"matcher": "^(" + "|".join(roles) + ")$", "hooks": [handler]}
        files[dest / "hooks/hooks.json"] = dumps(
            {"hooks": {e: [hook] for e in ("SubagentStart", "SubagentStop")}}
        )
        files[dest / "hooks/events.py"] = (SOURCE / "events.py").read_text(encoding="utf-8")
    files[MARKET] = dumps(catalog)
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["build", "check", "agents"])
    parser.add_argument("teams", nargs="*", help="team names for agents, or all")
    args = parser.parse_args()
    files = build()
    if args.action == "agents":
        # Manifest lives under the plugin's .codex-plugin directory.
        available = {
            p.parents[1].name.removeprefix("atlas-") for p in files if p.name == "plugin.json"
        }
        teams = available if args.teams == ["all"] else set(args.teams)
        if not teams or not teams <= available:
            parser.error("choose all or teams from " + ", ".join(sorted(available)))
        home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
        target = home / "agents"
        files = {
            target / p.name: text
            for p, text in files.items()
            if p.suffix == ".toml"
            and p.relative_to(PLUGINS).parts[0].removeprefix("atlas-") in teams
        }
        for path, text in files.items():
            if path.is_symlink() or (path.exists() and path.read_text(encoding="utf-8") != text):
                sys.exit(f"Refusing to overwrite a differing profile: {path}")
    elif args.teams:
        parser.error("team names apply only to agents")
    if args.action == "check":
        extra = {
            p
            for p in PLUGINS.rglob("*")
            if p.is_file() and p.suffix in {".md", ".py", ".json", ".toml"}
        } - files.keys()
        stale = {
            p
            for p, text in files.items()
            if not p.exists() or p.read_text(encoding="utf-8") != text
        }
        if extra or stale:
            sys.exit("Stale Codex output: " + ", ".join(map(str, sorted(extra | stale))))
    else:
        for path, text in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.exists() and path.read_text(encoding="utf-8") == text:
                continue
            path.write_text(text, encoding="utf-8")
    print(f"{args.action}: {len(files)} files")


if __name__ == "__main__":
    main()
