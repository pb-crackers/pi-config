# Browser verification and CI follow-through

Read the applicable section when planning/testing browser-visible behavior or
watching shipping checks. Follow repository instructions, workflow configuration
and release procedures for exact commands, shards, flags, services and gates.
Do not copy another project's suite names or alter protection/workflows without
scope. These checks add no repair approval or deployment authority.

## Planning and Build

Map affected browser flows to intended behavior and exact tests/commands,
including relevant shared components, accessible names, keyboard focus,
permissions, error/recovery states and browser-visible backend/transport changes.
Identify CI flags, realistic services/test data and the broader suite needed
when shared flows or implementation boundaries change. Carry this into the
engineering plan and relevant tickets; fast/unit checks alone cannot establish
browser coverage. If coverage is absent, plan focused tests or record the gap.

Update affected tests in the same PR for intentional behavior changes. Prefer
role/name or visible outcomes over styling selectors; preserve assertions such
as actual clipboard contents, focus, permission handling and error recovery.
Fix product regressions instead of weakening assertions. Do not hide duplicate
matches with `.first()` or extend timeouts without evidence of the actual cause.
Use observed red/green evidence where possible; do not invent reproduction.

## Candidate and check evidence

Before merge, run affected browser checks on the candidate integrated with
current main (or the recorded target), matching CI flags and realistic services.
Run the project's broader gate when affected scope requires it. Record exact
source/target revision, environment, commands, results and artifact/trace links.
A changed head/target or relevant setup invalidates affected evidence; rerun it
unless enforced combined-result checks cover the actual new candidate.
Post-merge tests or successful staging deployment cannot substitute for this.

For a failing job, pin its SHA, job/run, trace/artifacts and first meaningful
failure before rerunning. Distinguish stale test, product regression and
infrastructure/setup failure. Reproduce and correct the original case, show it
green, then rerun the affected broader gate. If reproduction is unavailable,
record the evidence limit; do not call it resolved without relevant verification.
Retry unchanged only for evidenced infrastructure failures; stop fruitless
retries and investigate or record the real blocker. Apply Build recovery and
acceptance-retention rules to fixes; no new routine fix permission.

## Shipping watch and post-merge

Discover required project checks and inspect actual branch/ruleset/queue
configuration; green fast checks, a mergeable label or requesting checks is not
enforcement. Unknown enforcement is not verified enforcement. Prepare checks before
requesting merge permission. Never merge or enable auto-merge until explicit user
permission covers the candidate/scope. Then use gated auto-merge only with enforced
combined-candidate checks; otherwise verify required checks and merge explicitly.
Never bypass checks, force a merge, or treat missing/pending/cancelled or
unexpectedly skipped checks as passing. Apply documented applicability rules.

While waiting, use a check watcher or inspect at least every ten minutes; keep
execution responsive and respect environment call limits. On failure inspect
logs/artifacts and follow the evidence/repair loop above in the same PR. Before
merge recheck current PR head, target freshness and checks tied to that candidate.
If enforcement is absent, record that explicit merge is a best-effort freshness
check, not an atomic guarantee. Do not silently change repository protection.

If the session cannot continue watching, persist PR/head, target, run/check
status, time last observed, blocker and exact next action in the existing task.
Report the actual stop; never claim background monitoring. Pending pre-merge
work uses `awaiting-merge`; distinguish awaiting user merge permission from a check
or other blocker. Preserve the tested preview and exact next action. No routine
per-check/ticket messages or separate manual-UAT handoff are required.

After merge, verify the actual merge SHA and watch applicable main checks and
deployment runs separately for that revision. A staging deploy cannot override
red browser CI. Investigate red results and repair task-caused regressions under
existing authority; record unrelated failures as linked follow-up rather than
silently expanding scope. Keep production promotion blocked until applicable
failures are resolved. Repeat agent acceptance for affected behavior and use project
hotfix/PR procedures, including applicable explicit merge permission; never bypass
gates. If fixes need further user decisions or release permission, record that boundary; do not infer production authority.
During an active post-merge repair, record its actual Build/Debug phase and
repair branch/PR while preserving the original merge history; `awaiting-merge`
applies only to an unmerged PR. If observation must pause, retain exact pending
follow-up without pretending the merge failed or the release succeeded. Record merged, main checks, staging
and production/readiness separately; mark unconfigured/unobserved steps honestly.
