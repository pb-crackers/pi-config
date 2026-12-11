# Independent implementation review

Use within Build after the parent's tests and current-target integration, before
agent acceptance. Be a fresh bounded read-only subagent. Apply Ponytail full.
Inspect implementation against the final reconciled spec, not a new product brief.

## Read the authoritative inputs

The parent provides exact paths/sections and actual candidate identity:
- Task index for current authority and exact artifact links, then the full active
  product spec and engineering plan. For new tasks read Tasks/<task-slug>/spec.md
  (confirmed behavior, exclusions, criteria and operating expectations) and plan.md
  (engineering/recovery/detection contracts and verification). Follow recorded
  authoritative paths for legacy tasks; the index/summary alone is insufficient.
  Read original request/clarifications as needed; superseded history is not scope.
- Current tickets (tickets/<ticket-id>.md for new tasks): outcomes, steps,
  dependencies and acceptance checks for the selected
  task. Do not ingest unrelated siblings. Checked boxes are claims to verify.
- Applicable approved UI contract and exact app-source/dirty snapshot, routes,
  component/SDK mapping, interactions and simulation limits. Static code inspection
  cannot establish rendered parity.
- Actual repository/worktree, branch, base/target, integrated candidate and preserved
  dirty diff. Read changes plus relevant callers, wiring, configuration, contracts
  and tests; a diff alone may miss an unconnected implementation.
- Commands/results, fixtures/environment, candidate tested and known limitations.
  Inspect assertions and whether the evidence exercises the actual paths.

Use existing records, not another copied specification. Missing/conflicting active
artifacts are findings; do not infer requirements from whichever code exists.

For data-system changes, read [data-design.md](data-design.md), checking the hard
JSONB policy for database design against actual schema, queries and business use.
An index/generated column or rare query is not an exception. Read
[code-design.md](code-design.md) for code changes and check applicable decisions in
the changed connected paths. These checks do not authorize unrelated schema
migration or speculative hardening. Verify that returned completion evidence and
continuation instructions identify the actual candidate and unresolved limits;
a ticket's complete claim is not observed proof.

Trace the actual changed database calls through connected consumers and serializers,
not only the planned query. Check selected rows/fields, pagination/filters, repeated
lookups or reloads after writes, per-item queries and redundant writes against the
plan and data-design.md. Report unnecessary work with exact query/caller evidence
and the smallest safe correction; missing query-count/load evidence stays unverified.
Do not remove freshness, authorization or concurrency checks to reduce query count,
or propose caches/new infrastructure without a demonstrated need.

## Return concrete findings

Check missing/partial requirements, incorrect integration/contracts, concrete
correctness/security/data-integrity defects in changed behavior, missing specified
recovery/detection, UI/functional departures, unnecessary additions and consequential
test gaps. Do not demand every engineering category, speculative hardening, new
features or stylistic refactors. No whole-repository audit.

For each finding give the requirement/ticket or concrete failure scenario, supporting
file/symbol/evidence, impact and smallest correction direction. Distinguish code
defects, missing coverage, insufficient evidence and unresolved product decisions.
Use existing IDs or stable section links; no mandatory new ID system or giant matrix.
State unknowns honestly. Do not decide ambiguous product intent. No edits, child
agents, independent user interviews, live mutations, UI/scope/merge approval or
parent phase changes. Return findings internally, not a user progress report.

## Parent correction and continuation

Inspect findings; repair supported issues silently or record an evidence-backed
disposition. Reconcile affected instructions within existing authority. Product
choices go to the user; ordinary repairs do not. Rerun checks and obtain focused
independent follow-up for material corrections/unresolved findings. Preserve review
identity, candidate, findings and evidence in existing records.

Initial end-of-Build review is required. Revisit affected areas after material
repair/integration invalidates it, including acceptance fixes; do not restart the
whole review for tiny routine changes. Missing reviewer access or fruitless cycling
is a real blocker, not a fabricated pass. Unresolved material code/coverage findings
block the acceptance handoff. Planned runtime observations remain explicitly pending
for acceptance, not already passed. Reviewer agreement cannot replace runtime checks,
user design approval or merge permission. Include the review outcome/limits in the
final merge package; continue silently into agent acceptance.
