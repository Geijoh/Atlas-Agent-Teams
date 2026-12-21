---
name: atlas-unreal
description: "Run the UI-Foundry Unreal Engine team for Slate, rendering, assets, architecture and QA"
---

# Coordinate unreal

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_unreal_architecture`](roles/atlas_unreal_architecture.toml) · Trace UI-Foundry runtime, editor and DeveloperTool module boundaries and asset compatibility.
- [`atlas_unreal_assets`](roles/atlas_unreal_assets.toml) · Review UI-Foundry materials, fonts, maps, asset generation and plugin-free export for designer safety.
- [`atlas_unreal_qualification`](roles/atlas_unreal_qualification.toml) · Independently assess UI-Foundry regression coverage and native, packaged and cross-platform evidence.
- [`atlas_unreal_rendering`](roles/atlas_unreal_rendering.toml) · Profile UI-Foundry frame costs, Slate invalidation, drawing, materials, batching and resource lifetime.
- [`atlas_unreal_slate`](roles/atlas_unreal_slate.toml) · Check UI-Foundry Slate and UMG tools for native editor behavior, accessibility and designer workflow.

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
