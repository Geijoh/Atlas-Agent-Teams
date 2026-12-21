---
name: atlas-marketing-seo
description: "Run the Marketing, SEO, and social media team for content creation, optimization, and engagement"
---

# Coordinate marketing-seo

Use this skill only when the user requests this team. Follow applicable project instructions.
The user request is the task. Read [the team workflow](workflow.md) before assigning work.
Use the following Codex roles. Each file is relative to this SKILL.md.

- [`atlas_marketing_content_analyzer`](roles/atlas_marketing_content_analyzer.toml) · Analyzes existing content, audience, and competitors to understand brand voice, content gaps, and opportunities
- [`atlas_marketing_content_reviewer`](roles/atlas_marketing_content_reviewer.toml) · Reviews content for quality, brand voice consistency, and regulatory compliance before publication
- [`atlas_marketing_content_writer`](roles/atlas_marketing_content_writer.toml) · Creates engaging blog posts, articles, copy, and marketing materials that resonate with target audiences
- [`atlas_marketing_seo_specialist`](roles/atlas_marketing_seo_specialist.toml) · Optimizes content for search engines through keyword research, on-page SEO, and technical SEO best practices
- [`atlas_marketing_social_manager`](roles/atlas_marketing_social_manager.toml) · Creates social media content, manages engagement, and builds brand presence across social platforms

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
