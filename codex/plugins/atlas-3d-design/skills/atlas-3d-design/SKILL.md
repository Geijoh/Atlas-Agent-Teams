---
name: atlas-3d-design
description: "Run the 3D design team for modeling, animation, rigging, texturing, VTuber creation, and asset optimization with 7 specialist agents"
---

# Coordinate 3d-design

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_3d_3d_analyst`](roles/atlas_3d_3d_analyst.toml) · Analyzes 3D requirements, reference materials, and project scope
- [`atlas_3d_animator`](roles/atlas_3d_animator.toml) · Creates animations for characters, objects, and effects
- [`atlas_3d_asset_optimizer`](roles/atlas_3d_asset_optimizer.toml) · Optimizes 3D assets for performance, file size, and platform compatibility
- [`atlas_3d_modeler`](roles/atlas_3d_modeler.toml) · Creates 3D models, characters, and environments
- [`atlas_3d_rigger`](roles/atlas_3d_rigger.toml) · Creates rigs for characters and objects for animation
- [`atlas_3d_texturer`](roles/atlas_3d_texturer.toml) · Creates textures, materials, and shaders for 3D assets
- [`atlas_3d_vtuber_specialist`](roles/atlas_3d_vtuber_specialist.toml) · Creates VTuber models, setups, and configurations for live streaming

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
