---
name: atlas-game-dev
description: "Run the Multi-engine game development team with Unity, Unreal, Godot, Three.js/R3F, and Orleans agents that collaborate through phased workflows"
---

# Coordinate game-dev

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_gamedev_asset_pipeline`](roles/atlas_gamedev_asset_pipeline.toml) · Asset pipeline and build engineer that manages asset import settings, build configurations, platform targets, content packaging, and CI/CD for game projects
- [`atlas_gamedev_code_explorer`](roles/atlas_gamedev_code_explorer.toml) · Deeply analyzes game project codebases by detecting engine type, tracing game systems, mapping architecture layers, and documenting dependencies across Unity, Unreal, Godot, Three.js, and Orleans projects
- [`atlas_gamedev_engine_dev`](roles/atlas_gamedev_engine_dev.toml) · Core engine and systems programmer that builds rendering pipelines, physics systems, memory management, ECS architectures, and low-level engine features across Unity, Unreal, Godot, and Three.js
- [`atlas_gamedev_gameplay_dev`](roles/atlas_gamedev_gameplay_dev.toml) · Gameplay and mechanics programmer that implements player controllers, AI behaviors, combat systems, inventory, UI/HUD, and game state machines across all supported engines
- [`atlas_gamedev_level_designer`](roles/atlas_gamedev_level_designer.toml) · Level, scene, and world designer that builds scene graphs, world layouts, spawn systems, trigger volumes, lighting, navigation meshes, and environment configuration
- [`atlas_gamedev_qa_tester`](roles/atlas_gamedev_qa_tester.toml) · QA and playtesting engineer that reviews game code for bugs, performance issues, memory leaks, platform compatibility, and adherence to engine-specific best practices

- Explicitly spawn subagents for independent assignments, in parallel within the available
  slots. Use the named custom type when available. Otherwise spawn a default subagent
  with the corresponding TOML's developer_instructions in its task. If delegation is
  unavailable, say so. Never simulate agent results or silently substitute a solo pass.
- Give each child its role name, concrete scope, project rules, relevant skills and required
  evidence. Children must not delegate. Keep discovery and reviews read-only. Batch excess
  tasks. Wait for results, inspect failures and close finished agents before the next wave.
- Follow the requested scope. For read-only review, use just the relevant specialists,
  synthesize findings and stop. For changes, confirm the plan before execution unless
  explicitly approved. Assign disjoint files. Serialize shared edits and integrations.
  Require separate authorization for deployment or destructive work.
- Verify findings against source. Report each contributing role, results, tests actually run,
  unresolved conflicts, skipped checks and pending approvals. Never count spawning as completion.
