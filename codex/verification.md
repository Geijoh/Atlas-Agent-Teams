# Codex verification

Tested the fork on macOS with Codex CLI 0.177.4 and Python 3.14.
The original Atlas base was `826a409`. The published package revision was `69e6484`.
The tests used isolated Codex homes and disposable Git fixtures.

## Live delegation

Three model-backed reviews ran in read-only sandboxes. The synthetic fixture included
an empty Slate menu icon and 4,096 collinear points rebuilt during each paint.
Each worker had to inspect the assigned file and return its evidence tag.
The coordinator had to return all relevant tags.

| Run | Worker | Child session start UTC | Completion UTC | Result |
| --- | --- | --- | --- | --- |
| Explicit Unreal roles | Slate | 05:27:31.773 | 05:27:39.300 | Empty icon identified |
| | Rendering | 05:27:34.909 | 05:27:47.587 | Per-paint work identified |
| | Qualification | 05:27:52.337 | 05:28:51.074 | Both findings independently checked |
| Automatic Unreal role selection | Slate | 05:30:15.555 | 05:30:25.714 | Correct random tag |
| | Rendering | 05:30:20.214 | 05:30:34.568 | Correct random tag |
| | Qualification | 05:30:41.404 | 05:31:00.952 | Correct random tag |
| Game-dev plugin only | Engine development | 05:33:06.817 | 05:33:22.595 | Paint tag |
| | QA | 05:33:14.609 | 05:33:24.980 | Menu tag |

Times are from local Codex session records on 2026-12-21 UTC. The first two runs
matched separate child IDs to their parent, native role metadata and completion messages.
The first two workers overlapped in each run. QA started after both completed.
The second run used [test_live.py](../scripts/test_live.py) and left role selection to
the coordinator. The third run used ordinary workers with bundled roles in a separate
profile without installed agent TOMLs. The final responses included all expected tags.
These checks demonstrate delegation and synthesis. They do not measure parallel speedup.

## Package checks

- Fresh marketplace installation from the GitHub branch and installation of atlas-unreal succeeded.
- All 13 packages installed together from a local checkout. Codex app-server listed 80 enabled
  skills, including all 13 coordinators and 13 status skills, with no skill discovery errors.
  All 13 exposed hooks and none registered external MCP servers.
- Parsed 67 unique TOML profiles. Checked role links, hook matching, installer idempotency,
  conflicting-profile protection and event redaction. All three offline tests passed.
- The generated output check, Python lint and all validation workflow shell steps passed locally.

## Limits

Live coverage includes two teams. The other eleven passed package checks only.
Hook discovery and synthetic logger events were tested. Live hook authorization and
event delivery were not exercised. The test did not run Unreal, compile project code,
contact a test PC, measure frame times, or qualify any UI-Foundry change.
No Claude runtime or desktop GUI test was performed. Remote plugin recommendation
and analytics requests produced warnings during testing. Local plugin loading,
model requests and the checked worker results succeeded.
