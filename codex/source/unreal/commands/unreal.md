## UI-Foundry for Unreal Engine

Start at the target checkout. Confirm UI-Foundry.uplugin, branch, worktree and task scope.
Read the applicable AGENTS.md and follow its current requirements, including ECU and
ui-foundry-development, handoffs and approval gates. Pass the paths and approved scope to
every specialist. The checkout owns product policy. Don't copy private handoffs, paths,
connection details, code or captures into the marketplace. If this is a fixture or a different
project, identify missing project context and limit claims accordingly.

1. Discovery. For a review, delegate independent questions in parallel to the relevant
   specialists. A UI change usually needs Slate and rendering. A module change needs
   architecture and qualification. For an explicit roster, use those roles. Ask for
   file and line references and concrete reproduction or verification steps.
2. Planning. Reconcile findings against the source. Show designer impact, implementation
   boundaries, test selection and open approvals. For read-only tasks, finish with the
   combined review. For changes, obtain plan approval before edits unless already granted.
3. Execution. Assign disjoint owners. One writer owns shared registration and build files.
   Preserve native editor UX, existing assets, runtime/editor boundaries and undo.
4. Review. Have a non-author review the integrated diff. Follow repository check selection,
   host isolation and platform rules. Never start editor sessions, reserve machines,
   deploy or change project assets outside the approved scope.
5. Summary. Name actual contributors, issues resolved, pending gates and rollback path.
   Separate portable checks, native compilation, automation, rendered review, packaged
   qualification, measured performance and human approval. Report skipped evidence.
