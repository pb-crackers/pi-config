---
name: dev-workflow
description: >
  Coordinate spec-driven Discussion, engineering Planning, autonomous Build,
  human UAT and Shipping with Obsidian records and isolated worktrees.
  Supports --auto for minor work within confirmed scope.
---

# Development Workflow

The parent owns decisions, integration, records and verification. Load the active
phase skill and applicable references. Questions/read-only reviews stay conversational.

## Lifecycle and completion

The normal path is Discussion → Planning → Build/test/fix → human UAT → Shipping
(`ship-feature`) → shipped. A reported bug starts with Debug/RCA before Discussion.
Discussion and Planning may loop as research resolves or exposes product choices.
Build may return to Planning for a technical replan, or Discussion for an unresolved
product/scope decision; failed UAT returns to the appropriate correction/Debug path.
Resume forward work under existing authority when the affected decision is settled.

The full workflow is complete only after Shipping's required steps and follow-through
are finished, or the user explicitly decides not to pursue the work and its records
and task-owned resources are safely closed out. Build passing, UAT acceptance or a
merge alone is not full completion. A pause, blocker or deferred feature stays open;
never label unshipped work as shipped.

## Start or resume

Verify project instructions, canonical repository, Git state/history and existing
task/worktree/outbox. For new repository-changing work, immediately fetch the
intended target and create a dedicated owned worktree and non-default branch
before phase work. Resume an existing task in its recorded worktree. Never switch
another task's checkout or discard dirty work. Follow [working-copy rules](references/working-copies.md)
for ownership, delegates, resource isolation and safe cleanup. Read-only and
capture-only work need no worktree. Load Ponytail full for code changes/delegates.

Use `/Users/phillipdougherty/obsidian-vault/notes-synced/` and [record rules](references/records.md)
for canonical tasks, queues and offline writes. Resume from Current state and
linked active requirements/approvals. Before phase work or transitions, update
phase, active ticket and next action; synchronize the matching queue. Update only
selected records; do not migrate unrelated history.

## Route the selected task

Check Record role first: groups coordinate tasks, not implementation. Select the
authorized task, not all siblings; record inherited authority with source/limits.
Tickets deliver narrow complete outcomes, not individual engineering steps.

| Entry or state | Next skill |
| --- | --- |
| Capture an idea/bug without starting work | `../capture-todo/SKILL.md` |
| Reported bug investigation or substantive diagnosis | `../debug-feature/SKILL.md` |
| New/unclear outcome or `discussing` | `../discuss-feature/SKILL.md` |
| `planning` | `../plan-feature/SKILL.md` |
| `approved` / `building` | `../build-feature/SKILL.md` |
| `awaiting-uat` | `../uat-feature/SKILL.md` |
| `approved-to-ship` / `shipping` / `awaiting-merge` | `../ship-feature/SKILL.md` |
| `done` | Report the recorded outcome; finish preserved pending cleanup |

## Specification and authority

Discussion resolves consequential product grey areas and establishes the intended
experience. Planning researches/engineers that spec into UI, tickets and checks;
product discoveries reopen only the affected decision. The phase skills own the
detailed work. One current task spec and its linked artifacts govern Build/QA;
replace superseded active decisions and preserve history under record rules.

Normal Discussion ends with user confirmation in chat; initial Build requires
plan approval. Record scope and its actual approval source in Build authorization;
recover it on resume, never infer authority from status or unrelated approval.

## Continue through delivery

Build runs silently through implementation/test/diagnosis/fix/retest, technical
replanning and ticket revisions until prepared human UAT. In-scope work needs no
renewed permission. Interrupt only for unresolved product/scope decisions, missing
permission/access, no viable in-scope next action, or user pause. Never lower
criteria or expand scope to pass checks.

Reported bugs use RCA → Discussion → Planning → Build → UAT. Routine failures
stay in Build; Debug handles uncertain/repeated/broader failures. Existing repair
authority survives a necessary scope conversation; no new fix permit is needed.

Human UAT records one result at a time, then reviews failures before routing fixes.
Agent tests are not acceptance. Follow [integration rules](references/integration.md)
for fresh target validation before UAT/merge and acceptance retention/focused
retesting after changes. Acceptance grants commit/push/PR/merge authority, not
separate release/deployment authority. Complete Shipping's required checks,
follow-through, records and owned-worktree cleanup without another shipping prompt.

## Autonomous mode (`--auto`)

Explicit --auto delegates minor work within confirmed scope through prepared human
UAT. Record Execution mode: auto and its authorization source; follow [auto procedure](references/auto.md).
The parent resolves ordinary gaps with a narrow product-consistent interpretation;
consequential uncertainty still needs the user. Headless task-specific Codex/Ponytail
reviews engineering Planning, not product completeness or permission.

Auto satisfies routine product/plan gates, tickets and mockups within scope;
silent Build, human UAT and Shipping authority remain unchanged. It grants no new
scope or tool permissions. Persist until disabled; never infer it from quoted flags
or another task.
