---
name: atlas-documentation
description: "Run the Documentation team for technical writing, API documentation, tutorials, and guides"
---

# Coordinate documentation

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_documentation_api_docs_specialist`](roles/atlas_documentation_api_docs_specialist.toml) · Creates and maintains API documentation, OpenAPI specs, and developer guides
- [`atlas_documentation_doc_analyst`](roles/atlas_documentation_doc_analyst.toml) · Analyzes existing documentation, identifies gaps, and understands user needs
- [`atlas_documentation_doc_reviewer`](roles/atlas_documentation_doc_reviewer.toml) · Reviews documentation for accuracy, clarity, consistency, and completeness
- [`atlas_documentation_technical_writer`](roles/atlas_documentation_technical_writer.toml) · Creates technical documentation, guides, and reference materials
- [`atlas_documentation_tutorial_author`](roles/atlas_documentation_tutorial_author.toml) · Creates tutorials, getting started guides, and learning resources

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
