---
name: plan-feature
description: >
  Research and design an agreed task through engineering and conditional UI
  workstreams, then reconcile design, validation and discrete tickets before Build.
---

# Plan Feature

Require an executable task in `planning`. Read its confirmed brief/RCA, active
criteria, decisions, relevant code/current diff and project conventions. Follow
`../dev-workflow/references/records.md`. Planning edits records and mockups,
not production code; use `prototype` for a bounded experiment when needed.

Read the project's lean `release-status.md` when present; open only relevant
linked sections and verify environment facts when they affect this plan. For
database changes, follow `../dev-workflow/references/database-release.md` for
history, isolated testing, classification and rollout design. Explain code/DB
deployment order and any expected post-merge work in the existing plan review.

Discussion establishes WHAT the product should do, feel and look like, and where
it belongs. Planning designs both engineering and UI for that outcome. Keep one
`planning` phase with engineering and UI workstreams; UI planning is required for
any interface impact, including browser-visible failure states from backend work.

## Investigate before designing

For substantial work, use bounded read-only subagents to investigate independent
engineering questions, then synthesize their findings before designing tickets:

- Codebase: trace the affected flow, existing capabilities/patterns, callers,
  state ownership, contracts and dependencies. Identify inspected files/symbols
  to reuse, extend or change, and proposed new files. Cover dependent behavior,
  compatibility, migrations and regression risks.
- External research: investigate relevant platform features, maintained open
  source, proven approaches and common pitfalls using current primary sources.
  Compare fit/gaps, compatibility and integration cost before choosing custom code.

Scale investigation to uncertainty: small familiar changes can be investigated
inline; reuse still-valid research. If delegation is unavailable, investigate
in the parent and record the limitation. Follow delegation/ownership rules in
`../dev-workflow/references/working-copies.md`; inspect returned evidence rather
than treating subagent conclusions as decisions.

Bring findings together into one engineering approach: what already exists,
what to reuse/change/create, why this approach fits, affected dependencies,
pitfalls and mitigations, and sources. Resolve conflicting findings and factual
unknowns or run focused experiments before ticket creation; do not pass open
engineering design questions to the implementer. Read
`../dev-workflow/references/integration.md` and record the inspected revision,
target/base and before-UAT/premerge checkpoints; future merges cannot be predicted.

If evidence changes intended behavior, challenges an agreed constraint or
exposes a missing product decision, explain the finding, affected requirement,
options and recommendation. Set `discussing`, use `discuss-feature`, update the
same brief and resume Planning after the decision. Pure technical refinements
remain here under existing authority. Do not defer discoverable questions to Build.

## Engineering plan

Explain HOW this task will work, with concrete names, contracts and examples.
Include only applicable details:

| Area | Design |
| --- | --- |
| Database | Tables/columns/types, defaults, relationships, constraints, indexes, access rules, migrations/backfills |
| APIs | Operations/endpoints, request/response shapes, validation, authentication/authorization, errors and consumers |
| App | User actions and promised outcomes, necessary interactions and disclosures, screens/components, state ownership and data flow |
| Background work | Supporting operations, whether necessary for the promised outcome, automatic recovery/fallback, and effect on the primary action |
| Compatibility | Affected callers, shared contracts, dependent changes and rollout implications |

Use project conventions; identify inconsistent patterns rather than copying
them blindly. Explain consequential engineering choices in plain language for
co-engineering. A file list or vague "update the flow" is insufficient; writing
every function in advance is unnecessary. Link diagrams/examples when helpful.

For meaningful failure risks, record how failure would be detected, the checks
that exercise it, and how to revert, disable or recover. Include applicable data
preservation, migration/backfill reversibility and compatibility constraints;
a code revert alone may not restore data. Use existing detection mechanisms
where sufficient. Keep this in the engineering plan and affected tickets,
proportional to impact: ordinary checks can suffice for a small reversible edit.
Do not invent monitoring infrastructure or deployment authority. Shipping will
reassess these assumptions against the final integrated candidate.

For UI impact, follow the planning/mockup section of
`../dev-workflow/references/ui-verification.md`. After engineering constraints are
understood, assign the bounded UI-planning worker; reconcile its component,
interaction and responsive decisions back into engineering before final tickets.
Mobile and desktop mockups must be standalone interactive local HTML files,
shown in the actual page/workflow context rather than isolated component demos,
browser-checked and corrected before presentation. Provide the HTML entry links;
follow ui-planning.md for artifact and interaction requirements.
One plan approval covers the reconciled workstreams.

## Tickets and validation

Confirm the task is one coherent capability. If distinct task-level outcomes
emerge, resolve their boundaries in Discussion. Load `../ticket-feature/SKILL.md`
for multiple deliverables or work larger than a fresh implementation context;
small changes remain in the task. Review size, coverage and blockers internally.
Each ticket must carry its implementation instructions from the synthesized
design and be independently verifiable after declared blockers pass. Present
ticket count, deliverables and dependencies within the existing plan review,
not ticket-by-ticket approval.

Map each success criterion to implementation and checks. Start from the agreed
user action and promised outcome, then distinguish the operations supporting it
from optional background activity.

Before proposing another message, control, step or screen, consider removal,
a better default, automatic handling and reuse of existing behavior. Name the
decision, correction, consequential outcome or necessary disclosure that would
otherwise be missing. A technical branch or failed request alone does not justify UI.

For consequential failures, specify the fallback and whether the promised outcome
remains achievable. Do not hide failed primary actions, uncertain outcomes, data
loss or material consequences. Resolve unsettled product choices before Build.

Define UAT cases with stable IDs, requirement links, setup, actions and expected
results. Include relevant internal handling and absence checks alongside visible
outcomes. Build prepares the candidate and evidence; UAT does not replace
automatable verification. Record commands, test environment/data and dependent
and whole-task integration checks. For browser-visible behavior (including shared UI
or backend/transport changes), use the Planning section of
`../dev-workflow/references/browser-ci.md` to specify affected flows, browser
tests and CI-equivalent setup alongside those checks.

## Build gate

Record one implementation plan containing the design, affected files/flows,
reuse evidence, ordered slices/tickets/blockers, criterion-to-check mapping,
UAT cases, mockups where applicable, risks/detection/recovery and unresolved
assumptions. Another
agent must be able to implement without inventing consequential behavior or
contracts. Resolve blocking questions; assign verification to nonblocking ones.

Normally present the detailed design and concise breakdown for user approval;
on approval set `approved` and continue to Build. Corrections remain `planning`.
Recorded `--auto` authorizes the plan within confirmed scope under dev-workflow's
rules. Before initial auto Build, follow `../dev-workflow/references/auto.md`
for the task-specific read-only Codex/Ponytail engineering-plan exchange. The
main agent resolves findings with evidence and owns the plan; reviewer agreement
is not product approval. Revisit that exchange for substantial design flaws,
not routine technical fixes. Missing/failed review is a blocker, not a skipped gate.
In-scope technical recovery under existing Build authorization
also returns directly to Build. Neither path skips design/readiness work or
represents an internal revision as newly user-reviewed.
