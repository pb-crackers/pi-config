---
name: plan-feature
description: >
  Research and engineer the confirmed product spec into a reconciled technical
  approach, UI contract, executable tickets and verification before Build.
---

# Plan Feature

Follow dev-workflow's preflight, records and authority rules. Require an executable
task in planning; read its current confirmed product spec, applicable RCA, decisions,
criteria, existing mockups, relevant code/diff and project conventions. Planning
changes the spec and mockups, not production code. Use prototype for bounded experiments.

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
change or create, why it fits, and pitfalls/mitigations. Where consequential, establish
expected workload/concurrency, acceptable latency and cost constraints; distinguish
verified facts from assumptions and resolve choices affecting the product with the user.
Resolve conflicting findings and blocking unknowns internally or through focused experiments. Do not leave
consequential engineering design for the Build subagent to invent.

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

Explain meaningful technical alternatives and tradeoffs in chat for co-engineering.
If research changes intended behavior or exposes a consequential product choice,
present the finding, options and recommendation; use discuss-feature for that decision,
update the same current spec and resume Planning. Keep settled decisions closed and
ordinary technical refinements within existing authority. If scope grows into distinct
capabilities, resolve task boundaries rather than expanding the assignment silently.

## Engineer the specification

Extend the current task spec with concrete HOW details, only where applicable:

| Area | Required detail |
| --- | --- |
| Database | Tables, columns/types/defaults, relationships, constraints/indexes, access rules, migrations/backfills |
| APIs | Operations, request/response contracts, validation, authentication/authorization, errors and consumers |
| App | Components/screens, data flow, state ownership, integration and agreed interactions |
| Operations and recovery | Triggers, ownership, completion/failure/uncertain outcomes, duplicate prevention, timeout/retry behavior, fallback, diagnostics and corresponding customer experience |
| Compatibility | Affected callers/dependencies, release order, recovery and regression risks |

Name inspected code anchors versus proposed paths. Explain consequential choices;
a file list is insufficient, while prescribing every function is unnecessary.
Use existing project patterns where appropriate; flag inconsistent precedents.
For meaningful failure risks, specify detection, verification and recovery/stop limits,
including data preservation and reversibility; a code revert may not restore data.

Read the lean release-status.md when present and open relevant linked evidence.
For database work, follow ../dev-workflow/references/database-release.md for history,
isolated tests, classification and code/DB rollout order, approval and post-merge work.
Follow ../dev-workflow/references/integration.md for inspected base/target and current-target
validation before UAT/merge. Plan known dependencies; do not predict future merges.

## Reconcile the UI and implementation

For interface impact, use ../dev-workflow/references/ui-verification.md and its UI-planning
reference. Reuse/refine the Discussion HTML and agreed direction; if absent, create
contextual interactive local HTML. Delegate coherent UI design and mockup work to a
design subagent with the confirmed experience, distinct customer presentations,
internal-only behavior, app design system, assets, engineering constraints and applicable
design skills—not an unfiltered backend state inventory. Use the documented inline
fallback when subagents are unavailable.

The parent agent reconciles research and design findings into one engineering plan,
resolves conflicting recommendations and creates the tickets. Reconcile component/SDK
choices, interactions and responsive behavior with engineering before final tickets.
Browser-check and correct mobile/desktop mockups before presentation. Preserve the exact proposed HTML revision and component mapping
in the existing UI contract. UI and engineering form one plan with one approval.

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
Define commands, fixtures/environments, regression/integration checks and human UAT
cases with stable IDs, setup, actions and expected results. For browser-visible changes,
follow ../dev-workflow/references/browser-ci.md for flows, CI-equivalent setup and coverage.
Tests verify the spec, not merely reproduce the implementation's choices.

Before Build, reconcile the product spec, engineering contracts, UI, tickets and checks;
replace superseded active decisions while retaining history. Resolve blocking questions;
label nonblocking assumptions and how they will be verified. A fresh implementer must
be able to build and validate without reconstructing chat or inventing behavior.

Present the engineering approach, UI, ticket breakdown, risks and rollout implications
for normal plan approval; on approval set approved and continue to Build. Corrections
remain planning. Recorded --auto and in-scope technical Build recovery use existing
authority. For initial auto Build, complete ../dev-workflow/references/auto.md's task-specific
Codex/Ponytail engineering review; failed/missing review blocks that path. Revisit it
for substantial design flaws, not routine fixes. Neither path skips readiness checks
or represents an internal revision as newly user-reviewed.
