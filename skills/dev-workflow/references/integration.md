# Integrating concurrent changes

Use the task's recorded remote and intended target branch (`origin/main` by
default), not whichever local branch happens to be checked out elsewhere.
The parent owns authenticated fetches and integration in the task's worktree.

## When to integrate

- Before a new worktree is created, fetch the target and start from its current
  remote-tracking revision. Record remote, target and base SHA. Respect a
  deliberately specified alternate base; do not silently change task lineage.
- During Planning, inspect affected callers, contracts, schemas/migrations and
  dependencies against that base. Note known concurrent work when available;
  do not assume other agents' unmerged work is present or predict future merges.
- Before final Build validation and UAT preparation, fetch and integrate the
  current target. Earlier integration is useful when overlapping changes land.
- Immediately before PR merge, fetch and check target freshness again. If the
  fetched target is not an ancestor of the candidate, integrate and revalidate
  before shipping; a clean PR conflict indicator alone is insufficient.

## How to integrate

Verify the owned worktree, feature branch and status first. Preserve task-owned
changes using permitted local checkpoints when necessary; never auto-stash,
discard, overwrite or commit unrelated work. Resolve an unsafe dirty-work
dependency before integration. Do not change another checkout or local main here;
Shipping synchronizes local main safely after owned-worktree cleanup.
While blocked by unsafe dirty work, preserve the current phase and record the
blocker; resolving it does not revoke existing task authorization.

Default to merging the fetched remote target into the feature branch, preserving
published history; follow an explicit project rebase policy when applicable.
Do not force-push or rewrite another writer's branch. If already integrated,
skip a redundant merge. Missing fetch access is a blocker, not proof of freshness.

Inspect incoming changes since the previously integrated target, merge conflict
resolutions, and the combined behavior. Even a clean text merge can break API
consumers, data contracts, migration ordering, shared state or dependent flows.
Trace affected requirements and callers, diagnose failures and make necessary
in-scope compatibility repairs under existing Build authority. Update affected
plans/tickets and invalidate stale check evidence. Never resolve conflicts by
blindly keeping one side or removing another task's behavior.

Run affected regression/integration checks and the required project gate against
the combined candidate; rebuild/rerender where relevant. Record fetched target
SHA, resulting candidate SHA plus any dirty diff/artifact identity, incoming
impact, repairs and check results. A new source revision needs fresh validation,
even when unaffected agent acceptance or recorded permissions remain applicable.
For browser-visible changes, follow [browser/CI verification](browser-ci.md): run affected browser
checks on this combined candidate with matching CI flags and realistic services;
broaden coverage when shared flows or implementation boundaries change.
Post-merge-only jobs do not supply pre-merge evidence. Refresh affected checks
when the target, source or relevant environment changes.

For a database-changing candidate, follow [database release](database-release.md):
rerun clean-install and representative populated-upgrade checks after integration,
including preservation, writes, permissions and app compatibility. A successful
merge or code build is not database verification. Before merging, establish safe
automatic-deployment ordering or an enforced existing guard; do not merge code
that will automatically run against an incompatible schema.

## Acceptance after integration

Agent-run runtime acceptance remains required. Evidence belongs to the tested
candidate; a new SHA alone neither invalidates unaffected observations nor grants
merge permission. Inspect the delta and affected behavior before retaining either.

- For unrelated incoming changes or behavior-preserving compatibility repairs,
  rerun affected checks and record why prior acceptance still applies. Refresh the
  preview/candidate identity and evidence. Retain explicit merge authorization only
  when its recorded scope covers the refreshed candidate; do not invent approval.
- Changed behavior or uncertain preservation returns affected criteria to Build
  validation and agent acceptance. Carry unaffected results with evidence. Material
  changes invalidate affected implementation review. Do not ask the user to retest
  ordinary repairs; disclose consequential in-scope adjustments in the final report.
- A dropped requirement, materially different product behavior or material departure
  from approved UI returns the affected decision to Discussion/Planning before
  proceeding. Technical diagnosis/repair/replanning stays within existing authority.
- Test success never authorizes merge. Before the first merge request, Shipping
  presents the report, current tested preview and PR. If material changes occur
  after merge approval, refresh that package and obtain applicable permission again.
  Routine verified behavior-preserving refreshes may retain permission within scope.

## Final merge race

Require explicit recorded merge permission for the actual candidate/scope before
merging or enabling auto-merge. Respect branch protection, required checks and
configured merge queues. Under [browser/CI rules](browser-ci.md), gated auto-merge
is allowed only after that permission and enforced combined-candidate checks.
Otherwise wait for all required checks and merge explicitly. Do not change
repository policy as part of ordinary shipping.

If the target advances, integrate and repeat affected validation/review/acceptance
unless the configured queue validates the combined result. Refresh the report and
preview if their evidence changes; apply permission rules above. Without enforced
combined checks, fetch immediately before merge and record best-effort freshness,
not an atomic guarantee. Stop fruitless moving-target retries with the precise
blocker and next action; do not claim background progress.
