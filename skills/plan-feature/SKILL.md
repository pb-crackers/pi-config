---
name: plan-feature
description: >
  Research and engineer the confirmed product spec into a reconciled technical
  approach, UI contract, executable tickets and verification before Build.
---

# Plan Feature

Follow dev-workflow's preflight, records and authority rules. Require an executable
task in planning; follow its index to the full product spec (`spec.md` for new work),
applicable RCA, decisions,
criteria, existing app preview, relevant code/diff and project conventions. Planning
engineers the spec and may edit bounded app UI source for review under shared UI
rules; no full backend implementation or live-data changes to stage a preview.

## Investigate the approach

For substantial work, delegate independent codebase investigations and online research
to subagents with bounded, read-only assignments under working-copy rules. Small familiar
changes can be researched inline. If delegation is unavailable, do the work and record
that limitation.

- Trace the affected flow, callers, data/state ownership and dependencies. Identify
  inspected files/symbols to reuse or change and proposed new paths; cover compatibility,
  security, migrations and regression risks.
- Use internet research to investigate maintained open-source tools, platform
  capabilities, proven approaches and common pitfalls before choosing an implementation.
  Consult current official documentation and credible implementation evidence. Compare
  the strongest suitable options for capability, maintenance, compatibility, reliability,
  license/adoption constraints and integration/operating cost; explain the recommendation. Prefer existing project capabilities
  when they fit. Reuse still-current research for familiar work rather than repeating
  it mechanically.

Synthesize findings into one approach with evidence: what exists, what to reuse,
change or create, why it fits, and pitfalls/mitigations. Where evidence is missing,
define a bounded investigation: hypothesis, baseline, observation/experiment,
decision criterion and stopping point. Preserve a rerunnable command and synthetic
fixture/probe with results in linked evidence. Separate measured results from estimates;
do not add a benchmarking project to work that needs none. Connect consequential choices
and resulting limits to confirmed expectations or explicit discretion. Investigate
actual service constraints; separate facts, hypotheses and unresolved user choices.
Where usage, timing, data handling, dependencies or operating costs could change the
architecture, surface the implication in concrete scenarios and resolve it before
choosing. Do not silently impose a restrictive default. Resolve factual conflicts
internally or through focused experiments; consequential missing expectations return
to Discussion. Do not leave consequential design for Build to invent.

## Design recovery and reconcile the experience

Design how each consequential operation completes, fails and recovers, then map
those outcomes to the confirmed customer experience. Several technical conditions
may share one presentation or remain internal. Keeping a failure internal requires
a defined handling strategy—not swallowing it or leaving the operation unresolved.

For external services, inspect current API/SDK documentation and existing client
behavior. Define applicable timeouts, retryable failures, replay safety, backoff/jitter,
attempt or elapsed-time limits, rate-limit handling and fallback after recovery is
exhausted. Check existing automatic retries to avoid multiplying them. Use supported
mechanisms where sufficient; justify choices where guidance is absent.

Consider prevention, automatic recovery, graceful degradation and existing behavior
before adding UI. A new interaction needs a concrete user decision, correction,
consequential outcome or necessary disclosure; a failed request alone does not justify
it. Preserve data and accurate outcomes: do not conceal failed primary actions,
uncertain results, data loss or material consequences.

Start operational planning with what must remain healthy and which failures or
degradation require action. Distinguish automatic recovery, diagnostic records and
human alerts. Confirm consequential operating needs and urgency; inspect whether
a delivery channel/owner actually exists. Missing decisions return to Discussion;
missing infrastructure stays an explicit dependency, never an assumed integration.
Plan the simplest supported signals, thresholds, destination/owner, correlation context,
noise control and failure-path verification. Logs alone do not deliver an alert.
Protect sensitive data; do not invent an alert platform or operational UI. Small
changes may need no new diagnostics; missing infrastructure/ownership is explicit.

Explain meaningful technical alternatives and tradeoffs in chat for co-engineering.
If research changes intended behavior or exposes a consequential product choice,
present the finding, options and recommendation; use discuss-feature for that decision,
update the authoritative product spec and affected plan, then resume Planning. Keep settled decisions closed and
ordinary technical refinements within existing authority. If scope grows into distinct
capabilities, resolve task boundaries rather than expanding the assignment silently.

## Engineer the specification

Write Tasks/<task-slug>/plan.md as instructions for Build, linked from the task
index. Keep spec.md authoritative for product requirements; reconcile confirmed
product changes there. Resume existing layouts under the record rules. In the plan,
state the chosen approach, why it meets the confirmed outcome, and what to implement,
in what order and how to prove it. Use direct actions and exact authoritative
links, not a narrative that leaves the next agent to design the solution. Retain
confirmed product decisions; reconcile changes instead of creating a second spec.
Include concrete HOW details only where applicable:

| Area | Required detail |
| --- | --- |
| Database | Tables, columns/types/defaults, relationships, constraints/indexes, access rules, migrations/backfills |
| APIs | Operations, request/response contracts, validation, authentication/authorization, errors and consumers |
| App | Components/screens, data flow, state ownership, integration and agreed interactions |
| Operations and recovery | Triggers, ownership, completion/failure/uncertain outcomes, duplicate prevention, timeout/retry behavior, fallback, diagnostics and corresponding customer experience |
| Compatibility | Affected callers/dependencies, release order, recovery and regression risks |

For database, data-flow, persistence or distributed-operation changes, read
../dev-workflow/references/data-design.md; its JSONB rule is mandatory for database
design. Model actual access patterns, correctness and resource cost before choosing
storage or coordination. Read ../dev-workflow/references/code-design.md when planning
code changes; select relevant principles and carry the resulting decisions/checks
into tickets. These are conditional design lenses, not requirements to add machinery.

Name inspected code anchors versus proposed paths. Explain consequential choices;
a file list is insufficient, while prescribing every function is unnecessary.
Use existing project patterns where appropriate; flag inconsistent precedents.
For meaningful failure risks, specify detection, verification and recovery/stop limits,
including data preservation and reversibility; a code revert may not restore data.

For each flag introduced or used to stage this feature's release, record its name,
owner, enabled-path production smoke checks and cleanup follow-up in the plan.
Define how to remove the flag safely once those checks pass, including any
deployment ordering needed by older running versions.

Read the lean release-status.md when present and open relevant linked evidence.
For database work, follow ../dev-workflow/references/database-release.md for history,
isolated tests, classification and code/DB rollout order, approval and post-merge work.
Follow ../dev-workflow/references/integration.md for inspected base/target and current-target
validation before UAT/merge. Plan known dependencies; do not predict future merges.

## Reconcile the UI and implementation

For interface impact, follow ../dev-workflow/references/ui-planning.md and
ui-verification.md. Use a bounded design subagent with current spec, agreed customer
presentations/internal-only handling, actual app components/SDK, assets, engineering
constraints and existing preview. Refine the real app in the owned worktree; no
reconstructed shell or default HTML-only handoff. The parent reconciles returned
design with engineering and tickets. Inspect mobile/desktop before presentation;
record exact source/snapshot, route/setup, component mapping and simulation limits
in the UI contract. Obtain explicit user UI approval, including in --auto, for new
or materially changed UI. A URL or resolved annotation alone is not approval.

## Tickets, checks and Build readiness

Use ticket-feature for multiple deliverables or work larger than a fresh implementation
context; small changes can stay in the task. Tickets are discrete complete outcomes,
independently verifiable after declared blockers, with implementation instructions and
precise spec/artifact links. Review coverage, size and dependencies internally; show
count, deliverables and blockers as part of the plan, not separate ticket approvals.

Map criteria to engineering and experience checks: internal handling, visible outcomes
and absence of unwanted interactions/disclosures. For consequential failures, verify
applicable bounded retries, safe replay, preserved data, exhausted-recovery behavior
and accurate customer outcomes—not just the presence of an error message. Link these
decisions/checks into affected tickets so Build implements rather than invents recovery.
Define commands, fixtures/environments and regression/integration checks. Plan agent
acceptance cases with stable IDs, setup, actions, expected observable outcomes and
the supported runtime tools/access needed. Resolve foreseeable testing dependencies
up front; include mobile/desktop and consequential recovery where relevant. For browser-visible changes,
follow ../dev-workflow/references/browser-ci.md for flows, CI-equivalent setup and coverage.
Tests verify the spec, not merely reproduce the implementation's choices.

Before Build, reconcile the product spec, engineering contracts, UI, tickets and
checks into a fresh implementer's assignment: exact active sources, sequencing,
setup, expected evidence and completion/blocker conditions. Replace superseded
active decisions while retaining history; resolve blocking questions and label
nonblocking assumptions with their verification. Distinguish observed facts from
proposals/uncertainty; code presence is not runtime proof. Link substantial research
rather than duplicating it. Implementation must not require reconstructing chat or
inventing consequential behavior.

## Independent review, then approval

Before presenting the completed plan, delegate a fresh read-only subagent under
../dev-workflow/references/plan-review.md. Give it the task index plus exact active
product-spec and engineering-plan paths (spec.md and plan.md for new work), tickets/,
approved UI/source target, original request/decisions/exclusions, relevant code/research
and this Planning skill's requirements. Include applicable data/code policy paths
and planned query shapes/counts or supporting evidence for database changes. Inspect findings,
correct supported gaps or record evidence-backed dispositions, then obtain focused
follow-up on unresolved/material corrections. Revisit after substantial revisions,
not every routine fix. Missing review is an unmet check, never a fabricated pass.
Use the same review contract in --auto via its existing task-specific Codex helper;
do not perform duplicate reviews. Reviewer agreement is not evidence or approval.

When --supervised is recorded, use ../dev-workflow/references/supervision.md at
meaningful investigation/direction and plan-readiness checkpoints. Its advice does
not replace this independent review or user approval.

Present the reconciled engineering approach, UI, tickets, risks, operating implications
and review outcome for normal plan approval. Approval authorizes in-scope Build,
agent acceptance and PR preparation, not merge. Set approved and continue to Build;
corrections remain planning. Recorded --auto and technical Build recovery retain
their bounded authority; neither skips readiness/review or supplies user UI approval.
