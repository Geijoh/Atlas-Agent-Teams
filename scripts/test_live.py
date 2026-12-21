"""Opt-in live Codex test. Requires atlas-unreal, its native profiles and Codex login."""

import json
import os
import secrets
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

PROMPT = """Use $atlas-unreal:atlas-unreal and its installed workflow for a read-only
review of this synthetic UI-Foundry fixture. Choose the appropriate two native specialist
profiles to review Menu.cpp and Paint.cpp in parallel, one each. Wait for both, then have
a third independent native QA specialist verify both issues and read QA.txt. Each must
read its assigned evidence tag itself, report it verbatim and give its finding and remedy.
Wait for QA. Summarize all three tags, role names, findings and verification limits.
Do not share tags in assignments. No edits, network, builds or access to other projects.
Use only the fixture and the installed team. No simulated reviews."""


def verify(events, tags):
    root = next(e["thread_id"] for e in events if e["type"] == "thread.started")
    children = [
        thread
        for event in events
        if event["type"] == "item.completed"
        and (call := event["item"]).get("tool") == "spawn_agent"
        and call["status"] == "completed"
        for thread in call["receiver_thread_ids"]
    ]
    assert len(set(children)) == 3, f"Expected three actual children, got {children}"
    assert events[-1]["type"] == "turn.completed"
    answer = [
        e["item"]["text"] for e in events if e.get("item", {}).get("phase") == "final_answer"
    ][-1]
    sessions = Path(os.getenv("CODEX_HOME") or Path.home() / ".codex") / "sessions"
    timings = {}
    for child in children:
        (path,) = sessions.glob(f"*/*/*/*{child}.jsonl")
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        meta = rows[0]["payload"]
        assert meta["source"]["subagent"]["thread_spawn"]["parent_thread_id"] == root
        role = meta["agent_role"]
        finish = next(
            row for row in reversed(rows) if row["payload"].get("type") == "task_complete"
        )
        tag = tags[role]
        assert tag in finish["payload"]["last_agent_message"], role
        assert tag in answer, f"Missing {role} evidence in synthesis"
        timings[role] = (rows[0]["timestamp"], finish["timestamp"])
        print(role, *timings[role], "evidence verified")
    slate, paint, qa = (
        timings["atlas_unreal_" + r] for r in ("slate", "rendering", "qualification")
    )
    assert max(slate[0], paint[0]) < min(slate[1], paint[1]), "Reviews did not overlap"
    assert qa[0] >= max(slate[1], paint[1]), "QA started before both reviews finished"
    print("PASS: overlapping reviews, independent QA, combined evidence")


def main():
    tags = {
        "atlas_unreal_" + r: secrets.token_hex(6) for r in ("slate", "rendering", "qualification")
    }
    fixture = {
        "UI-Foundry.uplugin": '{"FileVersion":3,"FriendlyName":"Synthetic UI-Foundry fixture"}',
        "Menu.cpp": f"// {tags['atlas_unreal_slate']}\nMenu.AddMenuEntry(Label, Tip, FSlateIcon(), Action);",
        "Paint.cpp": f"// {tags['atlas_unreal_rendering']}\n"
        + """int32 SExample::OnPaint(...) const {
    TArray<FVector2D> Points;
    for (int32 i = 0; i < 4096; ++i) Points.Add(FVector2D(i, 5));
    FSlateDrawElement::MakeLines(Out, Layer, Geometry, Points);
    return Layer;
}""",
        "QA.txt": tags["atlas_unreal_qualification"],
    }
    with TemporaryDirectory() as folder:
        subprocess.run(["git", "init", "-q", "-b", "codex/live-test"], cwd=folder, check=True)
        for name, text in fixture.items():
            (Path(folder) / name).write_text(text)
        result = subprocess.run(
            ["codex", "exec", "-s", "read-only", "--json", PROMPT],
            cwd=folder,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            text=True,
            check=True,
            timeout=600,
        )
        assert all((Path(folder) / name).read_text() == text for name, text in fixture.items())
        verify([json.loads(line) for line in result.stdout.splitlines()], tags)


if __name__ == "__main__":
    main()
