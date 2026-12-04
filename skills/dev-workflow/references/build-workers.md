# Fresh Build subagents

Use within authorized ticketed Build to limit implementation context. The main
agent remains coordinator; this is not a new approval gate or a requirement for
the user to reset sessions. Follow [working-copy ownership](working-copies.md).

## Assignment

Select one ready ticket under [ticket status rules](../../ticket-feature/SKILL.md).
Use a fresh subagent context without the accumulated chat transcript. Give it:

- Canonical task entry and exact ticket path, applicable brief/design/decision
  links, criteria and recorded Build authority. It must read the active linked
  requirements, not rely on the summary alone.
- For UI work, assigned UI contract sections, approved local HTML revision,
  viewport/input setup, production-component mapping and simulation limits.
  Open and inspect the relevant HTML before editing; a chat summary is insufficient.
- Absolute working copy, branch/base, writer ownership and runtime constraints;
  verify real Git state before writes. Serial subagents may reuse the owned task
  worktree only after the previous writer finishes; the coordinator does not
  edit that checkout while its subagent owns it. Concurrent writers need separate
  worktrees and an explicit integration step.
- Project instructions, `build-feature`, Ponytail full, assigned scope and checks.
  No child delegation, scope approval, shipping or human acceptance authority.
- Instruction to implement/test/diagnose/fix/retest silently within the assignment,
  record evidence in its ticket, then return internally. Leave status `building`
  for coordinator verification; do not advance siblings or the parent phase.

Existing records supply task-specific instructions; do not create a parallel
specification. If fresh isolated subagents are unavailable, record the limitation
and execute inline under the same authority and checks; do not claim a reset.

## Result and continuation

Require ticket outcome, actual worktree/branch/revision and dirty changes,
implementation summary, observed commands/results, durable evidence paths,
remaining issues and precise next action. UI results include mobile/desktop parity
evidence against the recorded target and any unresolved differences. Unperformed
checks remain unverified.
A failure or limit must include partial changes and the last actionable state;
never discard work or retry with an overlapping writer.

The coordinator inspects the candidate and evidence, integrates when needed,
runs applicable acceptance/regression checks and owns status changes. Returned
success alone is insufficient. For an in-scope failure, continue the repair loop
in a bounded subagent with the failure evidence and existing authority; no extra
user approval. Use Build recovery for uncertain causes. Stop a prior writer
before reassignment and preserve its changes. Escalate only Build's genuine
user-dependent blockers/decisions; resolve technical ones internally.

Refresh the task's Current state with verified results and the next ticket/action.
Continue ready work without ticket-completion chat or ending the user's turn.
All tickets validated still requires whole-task checks and prepared human UAT;
only the coordinator makes that handoff. Planning's separate auto reviewer remains
an engineering-plan reviewer, not the implementation subagent or UAT judge.
