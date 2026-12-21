"""Optional local Codex subagent lifecycle log. Never store prompts, paths or outputs."""

import hashlib
import json
import os
import sys
import time
from pathlib import Path


def main():
    data = json.load(sys.stdin)
    role = data["agent_type"]
    if not role.startswith("atlas_"):
        return
    directory = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "atlas-events"
    directory.mkdir(parents=True, mode=0o700, exist_ok=True)
    project = hashlib.sha256(os.path.realpath(data["cwd"]).encode()).hexdigest()[:20]
    record = {
        "time": int(time.time()),
        "event": data["hook_event_name"],
        "role": role,
        "agent": data["agent_id"],
    }
    with (directory / (project + ".jsonl")).open("a", encoding="utf-8") as stream:
        print(json.dumps(record), file=stream)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        pass  # Telemetry must never block work.
    print("{}")
