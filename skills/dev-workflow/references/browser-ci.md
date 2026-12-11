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

Planning/Build/UAT own the planned local browser verification. Shipping reuses
that evidence and watches required PR CI on the current integrated candidate;
pre-merge CI can supply combined-candidate browser coverage. Record source/target,
environment, commands or CI jobs, results and artifact/trace links. Revalidate
behavior affected by source, target or setup changes; a new SHA alone does not
require repeating unaffected local checks. Post-merge-only tests cannot replace
required pre-merge checks.

Shipping does not require all browser suites or CI services to run locally before
every push. Do not infer a mandatory local gate from an available package script.
Respect explicit project hooks and required checks. Use local services or containers
only when a specific scoped verification actually needs them, not merely to match
CI's infrastructure.

For a failing job, pin its SHA, job/run, trace/artifacts and first meaningful
failure. Distinguish stale test, product regression and infrastructure/setup failure.
Reproduce locally when useful, fix the supported cause and verify the original
case and applicable broader CI checks turn green. CI evidence can establish the
repair without mandatory local reproduction. If verification is unavailable, record
the limit; do not call it resolved. Retry unchanged only for evidenced transient
infrastructure failures; stop fruitless retries and investigate or record the real
blocker. Apply Build recovery and acceptance-retention rules; no new routine fix
permission.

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
