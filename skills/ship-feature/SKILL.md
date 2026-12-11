---
name: ship-feature
description: >
  Prepare an agent-tested task for merge review with results and a running preview;
  merge only with explicit user approval, then complete checks and cleanup.
---

# Ship Feature

Require recorded agent acceptance and shipping/awaiting-merge (or legacy
approved-to-ship with verified evidence). Read the current spec, accepted candidate,
approved UI, final diff and release obligations. Plan approval covers in-scope
commit/push/PR/check preparation. Test success/status never grants merge permission;
verify explicit applicable user authority before merging. Deployment and shared
service/database writes remain separately authorized. Check automation before push
or PR creation; do not trigger unauthorized merge/deployment indirectly.

Follow ../dev-workflow/references/integration.md for current-target integration,
acceptance applicability, final freshness and configured checks/queues. Use
../dev-workflow/references/browser-ci.md for required gate discovery, enforcement,
failure evidence, active watching and separate post-merge outcomes. Database work
also follows ../dev-workflow/references/database-release.md; merge authority alone
does not authorize shared SQL, deploy-guard changes or deployment.

## Commit, PR and CI repair loop

1. Inspect the accepted scope and final diff, preserve unrelated work, prepare
   required changelog/docs and set shipping. Reuse Build/UAT verification; commit
   task files, push and open/update the PR. Respect explicit repository hooks,
   but do not infer a pre-push requirement from every available test script.
2. Identify the required PR checks and watch them to completion. Record head,
   target, check results and evidence. Missing expected checks are unresolved;
   if CI is unconfigured, report that and the existing Build/UAT evidence honestly.
3. When CI fails, inspect its logs/artifacts and distinguish a product bug, stale
   test or infrastructure failure. Fix supported in-scope problems, run focused
   checks needed for the repair, push and watch CI again until required checks
   pass. Reproduce locally when useful; do not require local reproduction when
   CI provides the needed evidence. Retry unchanged only for evidenced transient
   infrastructure failures. Never bypass checks or weaken valid assertions.
4. Reassess affected acceptance after repairs or main integration. Reuse unaffected
   evidence; changed/uncertain behavior needs focused agent acceptance. New product
   decisions return to Discussion. Ordinary repairs need no renewed fix permission.

Shipping does not repeat the entire local Build/UAT suite or recreate CI locally
before every push. Docker/Colima and local service stacks are not workflow
prerequisites; use an environment only when a specific required check or repair
actually needs it. A general `check` script is not automatically a shipping gate.

## Prepare the final review package

After current-target integration and checks, assess scope alignment, affected
behavior/dependencies and sensitive paths, verification gaps, failure detection
and recovery cost. Compare actual diff/evidence with plan assumptions; record
candidate/target and a concise low/medium/high assessment with reasons and unknowns.
Scale evidence to impact; small changes need no new monitoring. Fix supported
in-scope findings through Build and refresh affected review/acceptance evidence.

Verify the actual tested app is running from the PR candidate, including preserved
dirty-state identity where relevant. Before claiming merge-ready, commit all
shipping changes and ensure tests/preview still represent that committed candidate.
Check the entry URL/state immediately before handoff. Follow UI/working-copy rules
for owned process/device, port, command, reproducible setup and persistence through
review. Native/non-UI work supplies the actual artifact/inspection entry instead of
a fictional browser link. Do not substitute a reconstructed HTML mockup for an app.

Present one concise package, not intermediate updates:
- PR link, candidate identity and explicit request for merge approval.
- Working local preview link at the relevant starting page, with needed setup and
  simulation/coverage limits, no secrets. Localhost is not automatically reachable
  from a phone/remote device; verify the actual review context without public exposure.
- Actual acceptance results in this form, with durable evidence linked as needed:

  | Test | Outcome | Notes |
  | --- | --- | --- |
  | Specific scenario | Passed / Failed / Blocked / Not run | Observation, repaired failure or limitation |

- Consequential in-scope behavior adjustments: planned versus actual behavior,
  reason and affected verification; do not bury these in test notes.
- Independent plan/build review outcome, remaining limits, risk and release obligations.

Set awaiting-merge, recording whether waiting for user permission or another gate.
Keep the preview available while the user reviews. Do not enable auto-merge or merge
without explicit authority. Required failed/unverified checks block readiness; report
the real blocker instead of claiming all done or asking the user to execute UAT.

## Merge after approval

Record approval source, scope and candidate. Fetch and satisfy integration/freshness,
required checks and combined-result queue rules immediately before merging. Verified
behavior-preserving refreshes may retain permission within its actual scope; material
changes require a refreshed report and approval. A new source SHA alone does not
require another fix permit. No gate/risk rating can grant missing permission.
Once authorized and gates pass, merge and continue closeout without another prompt.
If blocked, preserve candidate/evidence/preview and the precise next action.

## Follow through and close out

Verify the actual merged SHA and preservation of the task's changes. Watch applicable
main checks and existing deployment runs separately under the CI procedure. Observe
configured automatic deployments without inferring permission to initiate one.
Record failed/pending observations; red results block production promotion.

Apply ../dev-workflow/references/records.md: complete only delivered scope, reconcile
queue/log and preserve acceptance/check evidence. Required database rollout or
deployment still pending keeps the task shipping, with owner/blocker/next action
in Current state and release-status.md. Update group rollup without completing
siblings or unshipped outcomes. Ship missing required docs through the same gates.

After the review window, stop only task-owned preview/device resources no longer
needed. Preserve assets/evidence and verify no writer/process needs the owned worktree.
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
