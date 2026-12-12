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

## Retire feature flags after production smoke

Keep flag retirement open in the task and link it from release-status.md when
used. Record the flagged production revision, effective flag state and smoke
evidence. Smoke must exercise the feature enabled in production. Staging, an
off-path pass or an unverified result leaves retirement pending.

Once the enabled production smoke passes, prepare the cleanup immediately in
an owned worktree. Make the verified behavior unconditional. Remove the flag's
definition, reads, obsolete branches, config and environment wiring, and update
tests and docs that refer to it. Defaulting it on does not retire it. Use safe
ordering for older versions; remove external flag configuration once no running
version needs it. Follow existing merge, deployment and shared-config authority.

Verify the cleanup candidate works with the flag absent, then verify the
production revision and repeat affected smoke after the cleanup deploy. Keep
the task open with the exact pending action until retirement is verified.

## Close out the task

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
