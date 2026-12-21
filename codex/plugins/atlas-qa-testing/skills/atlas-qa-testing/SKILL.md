---
name: atlas-qa-testing
description: "Run the QA and testing team for automated testing, test coverage, performance testing, and quality assurance"
---

# Coordinate qa-testing

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_qa_automation_engineer`](roles/atlas_qa_automation_engineer.toml) · Creates automated tests, test suites, and CI/CD test integration
- [`atlas_qa_manual_tester`](roles/atlas_qa_manual_tester.toml) · Performs manual testing, exploratory testing, and user acceptance testing
- [`atlas_qa_performance_tester`](roles/atlas_qa_performance_tester.toml) · Conducts performance testing, load testing, and stress testing
- [`atlas_qa_qa_reviewer`](roles/atlas_qa_qa_reviewer.toml) · Reviews test coverage, test quality, and overall QA processes
- [`atlas_qa_test_analyst`](roles/atlas_qa_test_analyst.toml) · Analyzes test requirements, identifies test cases, and understands testing scope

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
