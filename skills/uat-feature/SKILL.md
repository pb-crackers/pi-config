---
name: uat-feature
description: >
  Exercise the approved outcome in the running app or actual artifact, silently
  repair/retest failures and record agent acceptance before merge review.
---

# Agent Acceptance

Require awaiting-uat and Build's prepared, internally checked and independently
reviewed candidate. Read current spec/criteria, approved UI and
Tasks/<task-slug>/uat.md under ../dev-workflow/references/records.md. Reconcile
cases against the agreed outcome, not whatever was implemented. Verify actual
source/dirty diff, integrated target, artifact/environment, fixture/setup and review
evidence. Stale/unavailable candidates return to Build preparation; missing setup
is not a product defect. Never ask the user to execute acceptance by default.

## Exercise and observe

Run silently using available headless browser or computer/device tools. Use the
actual running app, relevant entry routes, real interactions and observable outcomes;
non-UI work uses its actual service/artifact. Unit tests, mockups, element existence
and another agent's claims alone are insufficient. Follow UI verification for
mobile/desktop, approved design fidelity, keyboard/touch and native devices.
Exercise applicable success, consequential failure/recovery and regression cases.

Persist each case/attempt with setup, actions, expected and actual results, evidence,
executor and tested candidate. Use pending/passed/failed/blocked/skipped/not-run;
only observed successful required behavior is passed. Preserve earlier failures and
any historical human approvals as history, not fabricated agent observations.
Continue independent cases while recording prevented cases blocked. No routine
chat updates, case-by-case permission or human result prompts.

## Repair and retest

Diagnose, fix and retest in-scope failures through Build under existing authority.
Use debug-feature as Build recovery for uncertain/repeated/broader causes; technical
replans do not require a product interview. Restore agreed behavior without dropping
requirements, weakening checks or adding UI for each internal failure.

Record consequential in-scope behavior adjustments with before/after, reason and
affected verification for the final report. A materially different feature, dropped
requirement, substantial approved-UI departure or missing permission needs the user's
decision first. Reconcile changed spec/tickets/assignments/checks; never relabel an
internal correction as user approval.

After repairs record the new candidate, set awaiting-retest, rebuild/revalidate and
rerun failed/affected scenarios. Refresh affected independent implementation review
for material changes; retain unaffected evidence only under integration rules.
Preserve attempts and user-reported defects; agent runtime retesting now verifies
repairs, while the original user report remains verbatim. No endless symptom patches.

Investigate tool/access/environment problems before escalating the exact genuine
blocker. Missing observations stay unverified, never passed by timeout, silence or
an arbitrary retry count. An execution limit requires an honest checkpoint, not a
claim that work continues in the background.

## Continue to merge-review preparation

Required failed/pending/blocked/skipped/not-run cases prevent acceptance passing.
An explicit user scope adjustment/waiver identifies affected criteria and updates
the active spec; do not silently delete failures. When required cases and applicable
visual states pass, record session accepted and accepted candidate/limits, set
shipping and continue to ship-feature without a chat handoff. Agent acceptance is
not user UI approval or merge permission; legacy approved-to-ship cannot grant either.

Keep the tested local app/device available for the final preview and merge-review
window under UI/resource ownership rules. Record entry URL/state, command, port,
setup and candidate; close idle interaction sessions without killing the review app.
Preserve evidence outside temporary sessions. Never clean the preview prematurely
or claim an unavailable environment passed. Shipping presents the final results and
asks for merge permission; keep bugs active until confirmed merge/required rollout.
