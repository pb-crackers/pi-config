---
name: ticket-feature
description: >
  Split a researched task plan into narrow complete Obsidian implementation
  tickets, checking size, dependencies and acceptance coverage during Planning.
---

# Ticket Feature

Use within Planning for one executable task, not a grouping record. Read the
confirmed brief, engineering design, research and criteria. Follow
`../dev-workflow/references/records.md`; child tickets have no separate queue row.

## Define the work graph

Each ticket has one narrow complete deliverable, independently demoable or
verifiable once its declared blockers pass. It must fit a fresh agent context
including relevant design, implementation and validation. It is an executable
engineering assignment, not a reminder to work out the design later. Slice through
every layer needed for that outcome, not into "database", "API" and "UI" tickets.

Split separately useful outcomes with independent acceptance groups. Keep
supporting steps and relevant failure handling with the deliverable; do not
create a ticket per file, layer or edge case. A distinct capability needs a
task-boundary discussion, not a bigger ticket. No fixed ticket quota.

Make genuinely necessary preparation explicit. Wide mechanical migrations can
use expand → migrate bounded batches → contract, keeping intermediate changes
compatible. If batches cannot stay green independently, record the integration
branch and final integration gate rather than promising independent shipping.

Create/reuse `Tasks/<task-slug>/<ticket-id>.md` with stable IDs. Each records:

- Parent link, title, status and genuine blockers.
- One deliverable, demonstration, inclusions and excluded adjacent work.
- Parent criteria served and ticket-specific implementation steps: existing
  files/symbols to edit, proposed new paths, what to reuse, and required changes.
- Applicable schema/API/state/interaction details, dependency order and known
  pitfalls/mitigations from Planning. Keep shared contracts canonical with precise
  section links; include enough local detail to explain this ticket's changes.
- For UI impact, precise links into the approved UI contract: assigned HTML
  files/screens/states, preserved revision, production-component mapping and
  responsive/interaction checks. Keep the shared design canonical.
- Concrete acceptance examples covering promised outcomes and relevant fallbacks,
  with expected visible behavior and absence checks for interactions or disclosures
  that must not appear. Link shared product decisions, validation setup/commands,
  regression checks and evidence.
- Assigned writer/worktree/branch/ownership when claimed.

A fresh implementer should be able to read the ticket and its explicit design
links, implement it and verify the outcome without reconstructing the planning
conversation or inventing consequential behavior/contracts. Fix gaps before
Build; distinguish inspected code anchors from proposed paths, and revalidate
anchors when the candidate changes. Independently verifiable does not mean
independent of declared blockers or separately shippable.

Map all parent criteria to ticket checks or explicit whole-task integration
checks. Check omissions, duplicates, cycles, missing blockers and accidental
scope growth. Present count, titles, deliverables and blockers in the plan;
existing plan/auto/recovery authority covers the breakdown, with no ticket gate.

## Execution state

The coordinator owns authoritative ticket transitions and dependency release:

| Status | Meaning |
| --- | --- |
| `pending` | Not started; ready only after declared blockers are validated on the integrated candidate. |
| `building` | Claimed by one writer; implementation/testing or coordinator verification is underway. |
| `blocked` | Cannot proceed; record the reason, evidence and concrete unblocking action. |
| `validated` | Coordinator verified acceptance evidence and the integrated changes. |

Record writer/worktree/branch, assignment scope and claim before edits. A worker
returns results and evidence without marking its ticket `validated`, advancing
siblings or updating parent phase/acceptance. The coordinator inspects the actual
changes, integrates if needed, runs applicable checks and records verification
before releasing dependants. When working inline, it performs the same checks.
See `../dev-workflow/references/build-workers.md` for the handoff.

On failed verification, continue `building` for an actionable in-scope fix;
use `blocked` only when progress actually cannot continue. Reopen affected
validated tickets to `building` when claimed, otherwise `pending` (or `blocked`
with a reason), and invalidate stale dependent evidence. Preserve IDs, prior
results and useful work. All tickets validated still requires parent integration
checks, human UAT and merge. Keep task/queue state under the record rules.

Adapted from [Matt Pocock's to-tickets](https://github.com/mattpocock/skills/blob/abeeaf95660ba9e8b7c753eb38f441ca707a8823/skills/engineering/to-tickets/SKILL.md).
