---
name: ticket-feature
description: >
  Turn the engineered task spec into discrete implementation tickets with
  dependencies, complete instructions and independently verifiable outcomes.
---

# Ticket Feature

Use within Planning for one executable task, not a group. Read its current product
spec and plan (spec.md and plan.md for new work), engineering contracts, research,
approved UI direction and acceptance criteria.
Follow ../dev-workflow/references/records.md. Reuse stable IDs under
Tasks/<task-slug>/tickets/<ticket-id>.md for new tickets; resume recorded legacy
paths without renaming. Child tickets have no separate queue row.

## Slice the work

Each ticket delivers one narrow complete outcome, demoable or independently
verifiable once declared blockers pass. Include all necessary layers, not separate
database/API/UI tickets by default. Keep supporting steps and failure handling
with the outcome; do not create a ticket per file or edge case. Independently
verifiable does not mean dependency-free or separately shippable.

The assignment and relevant links must fit a fresh implementer's context. Split
separately useful outcomes with independent acceptance groups. A distinct capability
returns to Discussion for task boundaries, not a larger ticket. No fixed ticket quota.
Make necessary preparation explicit; broad migrations can use expand → bounded
migration batches → contract. If intermediate changes cannot stay green, identify
the integration branch and final gate rather than promising independent shipping.

## Write executable assignments

Write each ticket as direct instructions to its fresh implementer (“Implement…”,
“Preserve…”, “Verify…”), not merely a goal label or a summary of Planning. Each records:
- Current parent spec sections/criteria and applicable artifact revisions, stable
  ID/title, status, deliverable and exclusions.
- Concrete implementation steps: inspected files/symbols, proposed paths, reuse,
  changes and relevant dependency order/pitfalls from Planning.
- Exact canonical spec/contract paths and sections, source revisions or preserved
  dirty snapshots, applicable schema/API, state ownership and recovery contracts.
  Put exact resolvable paths to applicable [data-design](../dev-workflow/references/data-design.md)
  and [code-design](../dev-workflow/references/code-design.md) references in the ticket
  itself; the worker has no parent skill context. State task-specific choices with
  enough local detail to execute. Shared decisions stay in the spec;
  do not copy an entire plan or create competing contracts.
- For UI work, exact approved app-source/snapshot and assigned routes/interactions, app/SDK
  component mapping, and responsive/experience checks from the UI contract.
- Acceptance examples and expected results, setup/data/commands, regressions and
  evidence. Cover relevant internal handling, visible outcomes and absence of
  prohibited interactions/disclosures; do not invent screens for technical branches.
- Evidence to return: actual candidate/diff, observed checks/results and artifact
  paths, remaining uncertainty and permitted next action. State what completes the
  assignment and what specific missing decision/access would block it.
- Assigned writer, worktree/branch, scope and ownership when claimed.

A fresh implementer must be able to implement and verify from the ticket and its
explicit links without reconstructing chat or inventing consequential behavior.
Resolve design gaps in Planning. Distinguish inspected anchors from proposed paths
and revalidate anchors when the candidate changes.

Verify each ticket using only its delivered outcome and declared validated
prerequisites. Do not require unfinished downstream work for its own acceptance;
keep final connected behavior as an explicit integration check, or re-slice a ticket
that cannot establish its claimed outcome.

Map every parent criterion to ticket checks or explicit whole-task integration
checks. Check omissions, duplicate work, cycles, missing blockers and scope growth.
Present count, deliverables and dependencies in the plan's existing review;
plan/auto/recovery authority covers ticket breakdown, with no per-ticket approval.

## Track execution

The parent agent is the coordinator and owns status, verification and dependency release:

| Status | Meaning |
| --- | --- |
| pending | Not started; ready after blockers are validated on the integrated candidate. |
| building | Claimed by one writer; implementation/testing or coordinator verification underway. |
| blocked | Progress cannot continue; record evidence, reason and concrete unblocking action. |
| validated | Coordinator verified acceptance and integrated changes. |

Claim writer/worktree/branch/scope before edits. Follow
../dev-workflow/references/build-workers.md for assignment and returned evidence.
Subagents do not validate themselves, advance siblings or change the parent phase.
The coordinator inspects/integrates changes and verifies applicable checks before
releasing dependants; inline work requires the same verification.

Failed actionable verification stays building. Reopen affected validated tickets
to building when claimed, otherwise pending (or blocked with a reason), invalidating
stale dependent evidence. Preserve IDs, prior results and useful work. Reconcile
changed decisions with the parent spec and affected tickets/checks. Before continuing
after an agreed decision changes, reassess affected tickets, subagent assignments and
acceptance checks; superseded instructions must not remain executable. All tickets
validated still requires whole-task checks, independent implementation review,
agent acceptance and permission-gated Shipping; follow
record rules for task/queue state.

Adapted from [Matt Pocock's to-tickets](https://github.com/mattpocock/skills/blob/abeeaf95660ba9e8b7c753eb38f441ca707a8823/skills/engineering/to-tickets/SKILL.md).
