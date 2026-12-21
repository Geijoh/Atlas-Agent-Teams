---
name: atlas-data-science
description: "Run the Data science and machine learning team for data analysis, ML model development, and MLOps"
---

# Coordinate data-science

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_datascience_data_analyst`](roles/atlas_datascience_data_analyst.toml) · Performs statistical analysis, creates visualizations, and interprets results
- [`atlas_datascience_data_engineer`](roles/atlas_datascience_data_engineer.toml) · Builds data pipelines, ETL processes, and data infrastructure
- [`atlas_datascience_data_explorer`](roles/atlas_datascience_data_explorer.toml) · Analyzes datasets, identifies patterns, and understands data structure
- [`atlas_datascience_ml_engineer`](roles/atlas_datascience_ml_engineer.toml) · Develops machine learning models, feature engineering, and model optimization
- [`atlas_datascience_mlops_engineer`](roles/atlas_datascience_mlops_engineer.toml) · Manages model deployment, monitoring, and CI/CD for ML systems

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
