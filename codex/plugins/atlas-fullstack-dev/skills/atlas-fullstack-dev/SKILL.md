---
name: atlas-fullstack-dev
description: "Run the Full-stack development team with frontend, backend, QA, and DevOps agents that collaborate through phased workflows"
---

# Coordinate fullstack-dev

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_fullstack_backend_dev`](roles/atlas_fullstack_backend_dev.toml) · API and database specialist that builds backend services, designs RESTful/GraphQL APIs, manages database schemas, implements authentication, and handles business logic
- [`atlas_fullstack_code_explorer`](roles/atlas_fullstack_code_explorer.toml) · Deeply analyzes existing codebase features by tracing execution paths, mapping architecture layers across the full stack, understanding patterns and abstractions, and documenting dependencies
- [`atlas_fullstack_devops_engineer`](roles/atlas_fullstack_devops_engineer.toml) · CI/CD and infrastructure specialist that manages build pipelines, deployment configuration, environment setup, and operational concerns
- [`atlas_fullstack_frontend_dev`](roles/atlas_fullstack_frontend_dev.toml) · React/TypeScript frontend specialist that builds UI components, manages client-side state, implements routing, and ensures responsive, accessible interfaces
- [`atlas_fullstack_qa_engineer`](roles/atlas_fullstack_qa_engineer.toml) · QA specialist that reviews code for bugs, security vulnerabilities, missing tests, accessibility issues, and adherence to project conventions across the full stack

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
