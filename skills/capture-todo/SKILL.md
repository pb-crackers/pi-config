---
name: capture-todo
description: >
  Capture a named task, idea or bug in the project's Obsidian queue without
  starting Discussion, implementation or Git shipping.
---

# Capture Todo

Capture the request as intake, not a finished spec. Derive a short name/slug from
the supplied description; ask only when its meaning, project or identity is unclear.
Leave product clarification for Discussion when the user selects the task for work.

Use dev-workflow's vault location and ../dev-workflow/references/records.md to find
the project and matching queue. Check titles/symptoms, slugs and existing task links
to reuse matching items rather than silently duplicate them.

Record features/improvements in the existing feature index. Bugs use the active
table with reported, supplied priority or Untriaged, and known reported date.
Keep intake concise and unlinked until investigation; preserve longer reports in
linked report-only tasks when needed. Explicit update/reopen requests follow record
rules without another approval question. Preserve the user's detail and uncertainty;
do not invent acceptance criteria or engineering decisions.

If the vault is unavailable, follow the record rules for a durable outbox and state
that vault sync remains pending. Show the exact captured or queued entry and finish.
Obsidian handles persistence/sync; vault-only capture needs no worktree. Capture
requires no Git shipping, changelog, UAT or subagent run. Perform a separately requested Git action only within
that authorization; do not solicit one just because a task was captured.
