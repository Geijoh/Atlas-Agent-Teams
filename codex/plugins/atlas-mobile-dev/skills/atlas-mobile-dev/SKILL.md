---
name: atlas-mobile-dev
description: "Run the Mobile development team for iOS, Android, and cross-platform applications"
---

# Coordinate mobile-dev

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_mobile_android_developer`](roles/atlas_mobile_android_developer.toml) · Android developer that builds Android applications using Kotlin, Jetpack Compose, and Android libraries
- [`atlas_mobile_cross_platform_dev`](roles/atlas_mobile_cross_platform_dev.toml) · Cross-platform developer that builds applications using React Native, Flutter, or other frameworks
- [`atlas_mobile_ios_developer`](roles/atlas_mobile_ios_developer.toml) · iOS developer that builds iOS applications using Swift, SwiftUI, UIKit, and iOS frameworks
- [`atlas_mobile_mobile_analyst`](roles/atlas_mobile_mobile_analyst.toml) · Mobile requirements analyst that analyzes mobile development requirements, platform needs, and existing codebase
- [`atlas_mobile_mobile_qa`](roles/atlas_mobile_mobile_qa.toml) · Mobile QA engineer that tests mobile applications, performs device testing, and ensures quality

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
