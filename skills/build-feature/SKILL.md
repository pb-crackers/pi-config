---
name: build-feature
description: >
  Silently implement and test approved task tickets, diagnose/fix/retest until
  the entire outcome is validated, then prepare the candidate for user UAT.
---

# Build Feature

A delegated worker executes only its assigned ticket and returns evidence under
`../dev-workflow/references/build-workers.md`; it does not spawn workers, change
parent phase, validate ticket status or initiate UAT. The steps below describe
the coordinator's whole-task loop and the implementation checks workers use.

Require a ready plan and recorded `Build authorization` under dev-workflow.
Set `building`; read the current brief/design, criteria, tickets, decisions,
project instructions and diff. Follow Ponytail full, the record rules and the
owned working copy. For ticketed Build, use a fresh bounded worker per ready
ticket when supported, following `../dev-workflow/references/build-workers.md`.
The coordinator retains conversation, authority, sequencing and verification;
small unticketed work stays inline.

## Silent execution loop

Do the approved work without routine chat updates, ticket-completion messages
or "continue?" prompts. Record progress/evidence internally. Continue taking
authorized actions until the whole candidate is prepared for UAT, or the
integration rules permit return to Shipping. A completed slice, failed check or
internal technical replan is not a user handoff.

1. Take a ready ticket in dependency order, or the next slice for a small task.
   Keep the task's parent outcome, active slice, contracts and completion checks
   current internally. Record the writer claim before edits; verify returned
   evidence and integrate delegated work before releasing dependants.
2. Implement the smallest complete slice through affected layers and callers.
   Verify its acceptance criteria and dependent behavior. Add meaningful checks
   for nontrivial logic using observable behavior and requirement-based examples,
   not assertions mirroring implementation. Test failures/error handling too.
   For fixes, show the original check failing then passing when practical;
   record limits rather than claiming an unobserved red/green result.
3. Diagnose a local failure proportionately, fix and rerun the original scenario
   plus affected checks. For uncertain/repeated failures or contradicted design,
   use `debug-feature` as **Build recovery**; research/replan technically within
   existing scope. Do not accumulate symptom patches or lower criteria.
4. The coordinator records verification and marks `validated` only after checks
   pass on the integrated candidate. Worker completion is an internal handoff,
   not a user stop or dependency release. Split independent deliverables that
   outgrow a ticket through Planning under existing authority. Preserve IDs/evidence, reopen affected dependencies and resequence
   only for documented reasons. Distinct capabilities require a scope decision.
5. Repeat until all task criteria and whole-task integration checks pass. Review
   connected code for correctness, safety and scope fidelity: everything requested,
   nothing unrequested, no partial implementation. Independent review is optional
   for a concrete concern; fix accepted findings through the same writer/loop.

Use `../dev-workflow/references/integration.md` before final validation: fetch
and integrate current target, assess semantic impacts and rerun required gates.
Use `../dev-workflow/references/ui-verification.md` for UI craft, mockups and
conditional iOS build/device checks. For browser-visible changes or browser CI
failures, follow `../dev-workflow/references/browser-ci.md`: maintain behavior
assertions, investigate the original failure and verify the integrated candidate.
For database changes, follow `../dev-workflow/references/database-release.md`:
implement/test in isolation, preserve applied migrations, and keep shared writes
outside Build authority. Never claim unavailable checks passed.

Interrupt only for an unresolved product/scope decision, missing permission/access,
a blocker with no viable in-scope next approach, or explicit user pause/stop.
Investigate what can be resolved first; ask the precise question with evidence
and a recommendation. If an execution limit forces a stop, preserve the next
action and state the actual limit; do not imply work continues in the background.

## UAT handoff

Reconcile the planned UAT cases with the completed behavior and all active
criteria; add only justified coverage, never replace requested checks with what
happened to be built. Prepare `Tasks/<task-slug>/uat.md` under the record rules.
Record source revision/dirty diff, integrated target, artifact/build, environment,
setup, commands/results, evidence, limitations and applicable device ownership.
Keep evidence outside disposable interaction sessions.

For behavior-preserving post-acceptance integration, document retained acceptance
under the integration reference, set `shipping` and resume Shipping directly.
Otherwise prepare the actual running candidate/artifact, set `awaiting-uat` and
continue to `uat-feature`. The first user-facing handoff explains what is ready,
material limitations and the first UAT case. Do not ask whether to start UAT.
