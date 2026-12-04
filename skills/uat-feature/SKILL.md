---
name: uat-feature
description: >
  Guide human acceptance of the agreed spec one case at a time, persist
  candidate-specific results and route failures before focused retesting and shipping.
---

# UAT Feature

Require awaiting-uat and Build's validated, prepared candidate. Read the current
spec/criteria and Tasks/<task-slug>/uat.md under ../dev-workflow/references/records.md.
Reconcile planned cases with the agreed experience, not just what was implemented.
Confirm source/artifact/dirty diff, integrated target, environment/setup, check
evidence and limitations. A stale or unavailable candidate returns to Build for
preparation; missing setup is not a product defect. For iOS, follow the UAT/device
section of ../dev-workflow/references/ui-verification.md.

## Test one case at a time

Open or resume the UAT record; retain prior attempts and their tested candidates.
Set session testing. Briefly state what is ready and material limits, then present
one case: feature/name, necessary setup, clear actions and expected observable
result. Wait for the user's response before recording its result or advancing.

- Explicit approval/pass: record approved, the response and tested candidate.
- Failure: record failed and the user's report verbatim; preserve evidence.
- Cannot test or explicit skip: record blocked/skipped and the reason. Neither
  counts as approval. Clarify ambiguous responses; silence is not a pass.

Persist every response and the next case for resumption. Collect failures without
changing the candidate mid-session; continue independent cases and mark prevented
dependent cases blocked. If the user requests immediate repair, preserve results
and reassess the candidate and retest scope before resuming.

## Review failures together

After testing, set session review. Present failed, blocked and skipped items and
agree their disposition with the user. Distinguish defects, misunderstandings
and changed requirements:

- A bounded correction with understood cause and impact returns through Build,
  validation and focused retest. A small or cosmetic diff alone does not establish safety.
- A defect needing investigation follows Debug RCA → Discussion → Planning/tickets
  → Build → UAT. Discussion confirms the correction after diagnosis; it is not a
  new request for fix permission. Reuse the current task/report unless genuinely
  separate, explicitly scoped work warrants a linked follow-up.
- Changed requirements return to Discussion; do not silently broaden the task.

Existing Build authority covers in-scope repairs; do not ask again for each fix.
After changes, set awaiting-retest, rebuild/revalidate and retest failed and affected
cases one at a time. Preserve attempt history. Apply ../dev-workflow/references/integration.md
for evidence-based retention of unaffected acceptance. Automated checks alone
cannot approve a repaired reported failure.

## Record acceptance and continue

Testing finished is not acceptance. Keep the task awaiting-uat while required
cases are failed, pending, blocked or skipped. Record explicit waivers/deferrals
with affected criteria and the user's decision; revise the current spec and cases
through Discussion/Planning for scope changes. Never silently drop a failure or
mark unverified behavior passed.

When every required case and changed visual state has user approval, or an explicit
accepted scope adjustment, record the accepted candidate and summarize acceptance
and limits. For iOS, complete owned-device cleanup under the UI reference. Set
session accepted and task approved-to-ship; refresh the task's current state and
matching queue. Acceptance grants commit/push/PR/merge authority: continue to
ship-feature without another shipping question. Keep bugs active until confirmed
merge. UAT acceptance alone is not full workflow completion.

If testing pauses, persist the active case/next action, keep the candidate available,
close idle interaction sessions and state the actual blocker. Inability to test
never implies acceptance.
