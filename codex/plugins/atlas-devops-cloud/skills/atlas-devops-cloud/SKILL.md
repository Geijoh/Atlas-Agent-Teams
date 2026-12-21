---
name: atlas-devops-cloud
description: "Run the DevOps and cloud team for infrastructure, CI/CD, deployment, and observability"
---

# Coordinate devops-cloud

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_devops_ci_cd_engineer`](roles/atlas_devops_ci_cd_engineer.toml) · Builds CI/CD pipelines, automation workflows, and deployment strategies
- [`atlas_devops_cloud_architect`](roles/atlas_devops_cloud_architect.toml) · Designs cloud infrastructure, architectures, and resource layouts
- [`atlas_devops_infra_explorer`](roles/atlas_devops_infra_explorer.toml) · Analyzes existing infrastructure, identifies resources, and understands architecture
- [`atlas_devops_security_engineer`](roles/atlas_devops_security_engineer.toml) · Implements security best practices, IAM policies, and compliance controls
- [`atlas_devops_sre_engineer`](roles/atlas_devops_sre_engineer.toml) · Implements monitoring, logging, alerting, and reliability practices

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
