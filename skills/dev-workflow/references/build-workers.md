# Fresh Build subagents

Use within authorized ticketed Build to limit implementation context. The main
agent remains coordinator; this is not a new approval gate or a requirement for
the user to reset sessions. Follow [working-copy ownership](working-copies.md).

## Assignment

Select one ready ticket under [ticket status rules](../../ticket-feature/SKILL.md).
Use a fresh subagent context without the accumulated chat transcript. Give it:

- Canonical task entry and exact ticket path: this is the executable assignment.
  Supply exact active product spec and engineering plan paths/sections, contract/
  design/decision sections and artifact revisions
  or dirty snapshots, criteria and recorded Build authority. It must read the active linked
  requirements, not rely on the summary alone.
- For UI work, current UI contract, approved app-source revision/dirty snapshot,
  route/viewport/input setup, actual component mapping and simulation limits.
  Inspect the real app/source target before edits; a chat summary is insufficient.
  Extend approved UI and replace planned simulations without redesigning it.
- Absolute working copy, branch/base, writer ownership and runtime constraints;
  verify real Git state before writes. Serial subagents may reuse the owned task
  worktree only after the previous writer finishes; the coordinator does not
  edit that checkout while its subagent owns it. Concurrent writers need separate
  worktrees and an explicit integration step.
- Project instructions, `build-feature`, Ponytail full, assigned scope and checks.
  Read [code-design.md](code-design.md) for code changes and
  [data-design.md](data-design.md) for data-system changes; its hard JSONB policy
  applies to database design. Follow the ticket's applicable engineering decisions,
  not a generic checklist or newly invented architecture.
  No child delegation, scope/UI approval, parent acceptance verdict or merge authority.
- Instruction to implement/test/diagnose/fix/retest silently within the assignment,
  record evidence in its ticket, then return internally. Leave status `building`
  for coordinator verification; do not advance siblings or the parent phase.

Existing records supply task-specific instructions; do not create a parallel
specification. If fresh isolated subagents are unavailable, record the limitation
and execute inline under the same authority and checks; do not claim a reset.

## Result and continuation

Require ticket outcome, actual worktree/branch/revision and dirty changes,
implementation summary, observed commands/results, durable evidence paths,
remaining issues and precise permitted next action. Distinguish observed results,
estimates and recommendations; include exact blocker/missing input if unable to
finish. Report against ticket-local checks and declared prerequisites, keeping
whole-task integration separate. UI results include mobile/desktop parity
evidence against the recorded target and any unresolved differences. Unperformed
checks remain unverified.
A failure or limit must include partial changes and the last actionable state;
never discard work or retry with an overlapping writer.

**Worker timeout.** Check whether the timeout ended the worker or only the wait.
If the worker is still active, reconnect to it. If it stalled, stop it and confirm
it has released writer ownership before restarting. As soon as ownership is clear,
resume the same worker session when supported. Otherwise launch a replacement for
the same ticket in the same owned worktree. Preserve commits and uncommitted work.
Give the replacement the exact ticket, current diff, completed work, test results
and next unfinished step. Keep the ticket in Build, update its writer claim and
continue without a user prompt. If repeated timeouts prevent progress, diagnose
the cause before relaunching again.


The coordinator inspects the candidate and evidence, integrates when needed,
runs applicable acceptance/regression checks and owns status changes. Returned
success alone is insufficient. For an in-scope failure, continue the repair loop
in a bounded subagent with the failure evidence and existing authority; no extra
user approval. Use Build recovery for uncertain causes. Stop a prior writer
before reassignment and preserve its changes. Escalate only Build's genuine
user-dependent blockers/decisions; resolve technical ones internally.

Refresh the task's Current state with verified results and the next ticket/action.
Continue ready work without ticket-completion chat or ending the user's turn.
All tickets validated still requires whole-task integration/checks, independent
implementation review and agent-run acceptance. The parent verifies returned evidence
and continues silently; subagent success is not acceptance or merge permission.
Planning and implementation reviewers have separate read-only assignments and do
not replace actual runtime acceptance or user UI/merge approval.
