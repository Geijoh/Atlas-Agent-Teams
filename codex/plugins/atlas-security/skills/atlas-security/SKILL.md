---
name: atlas-security
description: "Run the Security team for code security, vulnerability scanning, threat analysis, and compliance"
---

# Coordinate security

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_security_compliance_officer`](roles/atlas_security_compliance_officer.toml) · Ensures compliance with security standards, regulations, and policies
- [`atlas_security_incident_responder`](roles/atlas_security_incident_responder.toml) · Handles security incidents, forensic analysis, and recovery
- [`atlas_security_control_reviewer`](roles/atlas_security_control_reviewer.toml) · Review defensive control requirements and regression evidence for approved changes.
- [`atlas_security_auditor`](roles/atlas_security_auditor.toml) · Review control coverage, remediation and secure engineering practices.
- [`atlas_security_threat_analyst`](roles/atlas_security_threat_analyst.toml) · Map data flows and trust boundaries for a defensive architecture review.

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
