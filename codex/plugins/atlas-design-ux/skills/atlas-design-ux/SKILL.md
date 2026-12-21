---
name: atlas-design-ux
description: "Run the Design and UX team for user research, UI/UX design, wireframing, and accessibility"
---

# Coordinate design-ux

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_design_design_reviewer`](roles/atlas_design_design_reviewer.toml) · Reviews designs for consistency, accessibility, and best practices to ensure design quality and compliance
- [`atlas_design_interaction_designer`](roles/atlas_design_interaction_designer.toml) · Designs interactions, animations, and micro-interactions to create engaging and intuitive user experiences
- [`atlas_design_ui_designer`](roles/atlas_design_ui_designer.toml) · Creates visual designs, layouts, and design system components to produce beautiful, consistent interfaces
- [`atlas_design_user_researcher`](roles/atlas_design_user_researcher.toml) · Conducts user research, interviews, and usability testing to understand user needs, behaviors, and pain points
- [`atlas_design_ux_designer`](roles/atlas_design_ux_designer.toml) · Creates user flows, information architecture, and UX strategies to design intuitive user experiences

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
