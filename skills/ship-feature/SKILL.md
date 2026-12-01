---
name: ship-feature
description: >
  Ship an accepted task through required checks, push/PR/merge, completion records
  and owned-worktree cleanup without asking again for shipping permission.
---

# Ship Feature

Require recorded UAT acceptance and `approved-to-ship`, `shipping` or
`awaiting-merge`. That acceptance grants commit/push/PR/merge authority, not
separate release/deployment authority. Follow
`../dev-workflow/references/integration.md` for before-gate integration, final
target freshness, required checks/queues and acceptance applicability. Follow
`../dev-workflow/references/browser-ci.md` for check discovery/enforcement,
failure evidence, active watching and separate post-merge outcomes. For database
changes, use `../dev-workflow/references/database-release.md`; merge authority
alone does not authorize shared SQL, deploy-guard updates or deployment.

1. Inspect approved scope and final diff. Prepare required changelog/docs, set
   `shipping` and commit only task files. Run every project-defined headless
   shipping gate before each push; never bypass a hook or silently ignore failure.
2. Push and open/update the PR automatically. Record head, acceptance evidence,
   commands/results and PR. Verify which project checks must pass and whether
   repository enforcement covers them. Watch checks to completion under the
   shared CI procedure; if none are configured, local gates remain evidence,
   not a claim of green remote/browser CI. Missing expected checks are unresolved.
3. For failures needing code changes, use Build's silent diagnosis/fix/test loop
   under existing authority. Apply integration rules to retain acceptance for
   evidenced behavior-preserving repairs; changed/uncertain behavior needs focused
   UAT. New product decisions return to Discussion. Do not ask again merely
   because the source revision or main changed.
4. After current-target integration and checks, assess the actual candidate's
   merge risk: approved-scope alignment, affected behavior/dependencies (including
   sensitive paths), verification gaps, recovery cost and failure detection.
   Compare the plan's assumptions with the final diff and evidence; document
   unknowns and material gaps, not a blanket assurance from passing tests.
   Record candidate/target revisions, a concise low/medium/high assessment with
   reasons, and remaining limitations in the task/PR. Scale evidence to impact;
   detection may be inapplicable and small edits need no new monitoring.
   Fix actionable in-scope findings through step 3, then refresh the assessment
   for the changed candidate. A rating alone adds no approval gate; unresolved
   decisions or unmet required checks still block merge. Apply acceptance rules
   for behavior changes; separate deployment remains outside shipping authority.
   When gates, risk findings and target-freshness requirements are satisfied,
   merge without asking. Respect configured combined-result checks/queues and
   refresh affected evidence if the candidate/target changes. If pending work
   forces a stop, record `awaiting-merge` and the precise blocker; do not claim merge.
5. Verify the actual merged SHA and preservation; watch applicable main checks
   and deployment separately under the shared CI procedure. Record failures or
   pending observation as follow-up; red results block production promotion.
   Apply record rules: complete only delivered scope, reconcile its queue/log,
   and preserve acceptance/check evidence. Required database rollout or deployment
   still pending keeps the task `shipping` with owner/blocker/next action in
   Current state and `release-status.md`; do not claim overall completion. Update
   group rollup without completing siblings or unshipped outcomes. Ship required missing docs through the same gates.
6. Preserve assets/evidence and verify no writer/process still needs the worktree.
   Follow `../dev-workflow/references/working-copies.md` for safe cleanup, including
   squash/rebase preservation and dirty/ignored work. Never force-remove or delete
   another task's worktree. Report pending cleanup explicitly.

Report merge, main-check and deployment/readiness outcomes separately, with
material limits and follow-ups. Explicitly state unapplied/unverified migrations,
required approval and next action. Merge success alone is not verified SQL,
green CI, staging success or production readiness. Never claim a blocked or
unobserved step complete.

Risk dimensions adapted from [Warp merge-risk](https://github.com/warpdotdev/common-skills/blob/8792394ff1b655e0af451b8fabb68ef0cfcbd208/.agents/skills/merge-risk/SKILL.md).
