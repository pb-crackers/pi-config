---
name: dev-workflow
description: >
  Coordinate spec-driven Discussion, engineering Planning, autonomous Build,
  agent acceptance and permission-gated Shipping with Obsidian records and isolated worktrees.
  Supports --auto for minor work within confirmed scope.
---

# Development Workflow

The parent owns decisions, integration, records and verification. Load the active
phase skill and applicable references. Questions/read-only reviews stay conversational.

## Lifecycle and completion

The normal path is Discussion ↔ Planning → independent plan review → plan/UI
approval → Build/test/fix → independent implementation review → agent acceptance
→ Shipping preparation/report → explicit merge approval → merge/closeout → shipped. A reported bug starts with Debug/RCA before Discussion.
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

Normal Discussion ends with user confirmation; initial Build requires plan approval
and user approval of new/materially changed UI. Plan approval covers in-scope Build,
agent acceptance, repairs and commit/push/PR/check preparation, not merge. Record
scope, candidate and actual authority source; recover them on resume. No status,
test result, annotation resolution or unrelated approval grants merge permission.
Inspect repository automation before push/PR for automatic merge/deploy side effects;
respect separate permissions rather than triggering them indirectly.

## Continue through delivery

Build runs silently through implementation/test/diagnosis/fix/retest, technical
replanning and ticket revisions through independent implementation review and agent
acceptance. Continue to the complete merge-review package without routine updates. In-scope work needs no
renewed permission. Interrupt only for unresolved product/scope decisions, missing
permission/access, no viable in-scope next action, or user pause. Never lower
criteria or expand scope to pass checks.

Reported bugs use RCA → Discussion → Planning → Build → UAT. Routine failures
stay in Build; Debug handles uncertain/repeated/broader failures. Existing repair
authority survives a necessary scope conversation; no new fix permit is needed.

Agent acceptance exercises the real candidate against the agreed spec and UI using
supported browser/computer/device tools, or the relevant non-UI artifact. Diagnose,
fix and retest failures internally; missing observations are not passes. Disclose
consequential in-scope behavior adjustments in the final report. A dropped requirement,
materially different feature or substantial approved-UI change needs the user's decision.

Follow [integration rules](references/integration.md) for current-target validation
and evidence retention. Shipping prepares the PR, checks, risk assessment and
Test/Outcome/Notes report with a working local candidate preview, then requests
merge approval. Keep the preview available during review. Only explicit applicable
merge authority permits merging; deployment/shared writes remain separate. After
merge finish checks, records, safe resource/worktree cleanup and local-main sync.

## Autonomous mode (`--auto`)

Explicit --auto delegates minor work within confirmed scope through agent acceptance
and merge-review preparation. Record Execution mode: auto and its authorization source; follow [auto procedure](references/auto.md).
The parent resolves ordinary gaps with a narrow product-consistent interpretation;
consequential uncertainty still needs the user. Headless task-specific Codex/Ponytail
reviews engineering Planning, not product completeness or permission.

Auto satisfies routine product/plan gates within scope, with the same independent
reviews, tickets and acceptance evidence. New/materially changed UI still needs
user approval; merge always needs explicit authority. It grants no new scope,
deployment or tool permissions. Persist until disabled; never infer it from quoted
flags or another task.
