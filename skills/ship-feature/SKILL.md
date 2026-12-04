---
name: ship-feature
description: >
  Ship an accepted task through required checks, push/PR/merge, completion records
  and owned-worktree cleanup without asking again for shipping permission.
---

# Ship Feature

Require recorded UAT acceptance and approved-to-ship, shipping or awaiting-merge.
Read the current spec, accepted candidate, final diff and recorded release obligations.
Acceptance grants commit/push/PR/merge authority, not separate deployment or shared
service/database mutation authority.

Follow ../dev-workflow/references/integration.md for current-target integration,
acceptance applicability, final freshness and configured checks/queues. Use
../dev-workflow/references/browser-ci.md for required gate discovery, enforcement,
failure evidence, active watching and separate post-merge outcomes. Database work
also follows ../dev-workflow/references/database-release.md; merge authority alone
does not authorize shared SQL, deploy-guard changes or deployment.

## Prepare and verify the candidate

1. Inspect the final diff against the current spec and acceptance: everything
   requested, no unrequested changes. Prepare required changelog/docs, set shipping,
   refresh Current state and commit only task files. Run every project-defined
   headless shipping gate before each push; never bypass hooks or ignore failures.
2. Push and open/update the PR. Record head, acceptance evidence, commands/results
   and PR. Identify required project checks and whether repository enforcement
   covers them; watch to completion under the CI procedure. No configured remote
   checks does not imply green remote/browser CI; missing expected checks remain unresolved.
3. For failures requiring code changes, use Build's silent diagnosis/fix/test loop
   under existing authority. Retain acceptance only for evidenced behavior-preserving
   changes under integration rules; changed or uncertain behavior needs focused UAT.
   New product decisions return to Discussion. Keep spec, tickets and checks coherent.
   A changed source revision or main alone does not require renewed fix permission.

## Assess risk and merge

After current-target integration and checks, assess the actual candidate against
approved scope, affected behavior/dependencies and sensitive paths, verification
gaps, failure detection and recovery cost. Compare planned assumptions with the
final diff and evidence; record candidate/target revisions, a concise low/medium/high
assessment with reasons and material unknowns in the task/PR. Scale evidence to
impact; small changes need no new monitoring. Passing tests alone is not a risk assessment.

Fix actionable in-scope findings through Build and refresh affected evidence and
the assessment. A risk rating introduces no approval gate; unresolved decisions
and unmet required checks still block merge. Apply acceptance rules to behavior
changes and respect separate release authority.

When gates, risk findings and target-freshness requirements are satisfied, merge
without asking again. Respect combined-result checks/queues; refresh evidence
when candidate/target changes. If blocked, record awaiting-merge and the exact
blocker/next action; do not claim merge or unobserved background progress.

## Follow through and close out

Verify the actual merged SHA and preservation of the task's changes. Watch applicable
main checks and deployment separately under the CI procedure. Record failed or
pending observations as follow-up; red results block production promotion.

Apply ../dev-workflow/references/records.md: complete only delivered scope, reconcile
queue/log and preserve acceptance/check evidence. Required database rollout or
deployment still pending keeps the task shipping, with owner/blocker/next action
in Current state and release-status.md. Update group rollup without completing
siblings or unshipped outcomes. Ship missing required docs through the same gates.

Preserve assets/evidence and verify no writer/process still needs the owned worktree.
Follow ../dev-workflow/references/working-copies.md for cleanup, including squash/rebase
preservation and dirty/ignored work. Never force-remove a dirty worktree or delete
another task's worktree/branch. Report pending cleanup explicitly.

After task-owned worktree cleanup, fetch the canonical remote again and fast-forward
local main (or the configured default branch) to its remote-tracking branch. If it
is checked out, use a fast-forward-only merge only in a clean checkout with no other
task owning it; otherwise update the branch ref only after confirming it is not checked
out and has fast-forward ancestry,
using the expected old SHA to guard against concurrent changes. Never switch another
task's checkout, reset, force, stash or discard local work to make it match. If local
commits, dirty state or active ownership prevent safe synchronization, preserve them
and report the pending sync and next action. Verify and record equal local/remote
SHAs before claiming local main is current.

Report merge, main-check and deployment/readiness outcomes separately. State
unapplied/unverified migrations, required approvals, remaining obligations and next
actions. Mark the workflow complete only when required shipping steps are verified;
merge alone is not verified SQL, green CI, staging success or production readiness.
Never report blocked or unobserved steps complete.

Risk dimensions adapted from [Warp merge-risk](https://github.com/warpdotdev/common-skills/blob/8792394ff1b655e0af451b8fabb68ef0cfcbd208/.agents/skills/merge-risk/SKILL.md).
