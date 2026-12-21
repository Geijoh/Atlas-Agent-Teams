---
name: atlas-vercel-gen-ui
description: "Run the Specialized team for building generative UI applications with Vercel, Next.js, AI SDK, and AI Elements"
---

# Coordinate vercel-gen-ui

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_nextjs_dev`](roles/atlas_nextjs_dev.toml) · Next.js developer specializing in generative UI applications.
- [`atlas_vercel_ai_elements_dev`](roles/atlas_vercel_ai_elements_dev.toml) · frontend developer specializing in AI-powered UI components using ai-elements.
- [`atlas_vercel_ai_sdk_expert`](roles/atlas_vercel_ai_sdk_expert.toml) · expert in Vercel AI SDK for building AI-powered applications.
- [`atlas_vercel_deployment_specialist`](roles/atlas_vercel_deployment_specialist.toml) · Vercel deployment expert specializing in deploying generative UI applications.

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
