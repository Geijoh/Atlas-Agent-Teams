# Atlas for local Codex

Each team installs independently. A coordinator skill selects specialists, delegates
work, waits for results and integrates findings. Each package includes a status skill,
role definitions, the team's workflow and its domain skills. Only install the teams
you need to limit context and avoid competing skill suggestions.

## Install

Use a Codex client with plugin marketplace and subagent support. Tested on macOS
with Codex CLI 0.177.4. Choose one marketplace source.

```sh
# Published fork
codex plugin marketplace add https://github.com/Geijoh/Atlas-Agent-Teams.git

# Alternatively, for development from this repository root
codex plugin marketplace add "$PWD"
```

Install a team. Replace `unreal` with a key from the table below to add another.

```sh
codex plugin add atlas-unreal@atlas-codex
codex plugin list --marketplace atlas-codex
```

For native named profiles use Python 3.11+ from the same revision of the fork.

```sh
git clone https://github.com/Geijoh/Atlas-Agent-Teams.git
cd Atlas-Agent-Teams
python3 scripts/codex.py agents unreal
```

The installer writes five profiles under `$CODEX_HOME/agents` (normally
`~/.codex/agents`). It accepts multiple team keys or `all`. Identical profiles are
skipped. A differing profile stops the install before writes. Check existing files,
save any edits separately, then move only the conflicting Atlas files aside to update.
Profiles are personal to the selected Codex home. Restart the client or open a new
thread to refresh discovery. The plugin-only route delegates using the same instructions
through default workers. It needs no separate profile installation.

## Using teams

| Key | Coordinator | Roles | Focus |
| --- | --- | ---: | --- |
| unreal | `$atlas-unreal:atlas-unreal` | 5 | UI-Foundry, native Unreal tools and qualification |
| game-dev | `$atlas-game-dev:atlas-game-dev` | 6 | Multi-engine game development |
| fullstack-dev | `$atlas-fullstack-dev:atlas-fullstack-dev` | 5 | Frontend, backend, QA and operations |
| design-ux | `$atlas-design-ux:atlas-design-ux` | 5 | Interaction, research and visual design |
| 3d-design | `$atlas-3d-design:atlas-3d-design` | 7 | Models, materials and animation |
| data-science | `$atlas-data-science:atlas-data-science` | 5 | Analysis, data pipelines and ML |
| devops-cloud | `$atlas-devops-cloud:atlas-devops-cloud` | 5 | Infrastructure, CI and reliability |
| documentation | `$atlas-documentation:atlas-documentation` | 5 | API references, tutorials and review |
| marketing-seo | `$atlas-marketing-seo:atlas-marketing-seo` | 5 | Content, SEO and social |
| mobile-dev | `$atlas-mobile-dev:atlas-mobile-dev` | 5 | iOS, Android and cross-platform |
| qa-testing | `$atlas-qa-testing:atlas-qa-testing` | 5 | Test analysis, automation and performance |
| security | `$atlas-security:atlas-security` | 5 | Defensive control review, remediation and compliance |
| vercel-gen-ui | `$atlas-vercel-gen-ui:atlas-vercel-gen-ui` | 4 | Next.js, AI SDK and AI Elements |

Example requests

> $atlas-unreal:atlas-unreal Review one editor command in parallel for icon coverage
> and module lifetime. Have QA verify both findings. Stop before implementation.

> $atlas-game-dev:unreal Explain how the selected widget handles player input.

> $atlas-unreal:status Summarize pending approvals and completed reviews.

Request parallel work explicitly. Concurrency depends on available agent slots and
permissions. Additional agents use additional model tokens. For task execution, review
the plan before approving changes. In noninteractive sessions, a request needing
approval may end at the plan. A read-only review can finish in one turn.

### UI-Foundry

The [Unreal workflow](source/unreal/commands/unreal.md) routes to the target checkout's
AGENTS.md, ECU and ui-foundry-development guidance. It contains no project source or
private host configuration. Roles cover module architecture, Slate and UMG, render cost,
asset generation and independent qualification. Project policy and scoped approvals apply
to every child. Source review cannot establish measured performance or hands-on approval.

### Integration boundaries

- The 54 upstream domain skills are packaged alongside 13 coordinators and 13 status
  skills. Codex uses its own model, permissions and sandbox. Role instructions are
  guidance. Use a read-only sandbox when writes must be prohibited.
- External MCP servers are optional. Configure approved servers in the target Codex
  environment. The Codex plugins omit upstream server launch commands and credentials.
- The security team focuses on defensive control validation, triage of supplied reports
  and regression coverage. Its control reviewer replaces the offensive testing role.
- Optional local hooks use Python 3 on PATH. Review them in the client's hooks interface
  before enabling. They match named Atlas subagent starts and stops and record Unix time,
  role, event and agent ID under `$CODEX_HOME/atlas-events/<working-directory-hash>.jsonl`.
  There is no tool argument or transcript logging. Default workers and untrusted hooks
  provide no named-role history. Status also uses the current conversation. Remove the
  relevant log to clear its history.
- Remove a team with `codex plugin remove atlas-unreal@atlas-codex`. If you installed
  native profiles, separately move the matching files listed in that team's
  `skills/atlas-<key>/roles/` out of the Codex agents directory. Keep unrelated profiles.

## Development and verification

Edit upstream team content in `teams/` or Codex overrides in `codex/source/`.
Run `python3 scripts/codex.py build` and commit the generated plugin folders and
`.agents/plugins/marketplace.json` together. Each plugin must be self-contained after
Codex copies it to the local cache. The build keeps source roles and workflows in sync.
Review any obsolete generated files reported by `check` before removing them.

```sh
python3 scripts/codex.py check
python3 scripts/test_atlas.py
python3 scripts/test_plugins.py
# Opt-in, uses real model calls and local Codex session history
python3 scripts/test_live.py
```

The first two checks run offline. The third uses the installed Codex CLI with a
temporary home to load every plugin, inspect skills and verify hook discovery.
The live check requires Codex login, the Unreal plugin, its five native profiles,
local session history and capacity for a parent plus two concurrent children.
It creates a temporary synthetic Git project, runs Codex read-only, verifies the
actual child IDs, assigned roles, overlapping lifetimes, QA ordering and random evidence
tags, then removes the project. It leaves normal Codex session records in that profile.
See [verification results](verification.md) for coverage.
