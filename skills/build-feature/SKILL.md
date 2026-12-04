---
name: build-feature
description: >
  Silently implement the approved spec through its tickets, diagnose/fix/retest
  and internally verify the whole outcome before prepared human UAT.
---

# Build Feature

Follow dev-workflow's preflight, records and authority rules. Require the reconciled
spec, ready plan and recorded Build authorization. Set building; read the current
spec/criteria, assigned tickets, decisions, project instructions and actual diff.
Verify the ticket and linked artifact revisions agree with the current spec before
editing; reconcile stale assignments rather than building superseded decisions.
Use the owned worktree and Ponytail full.

For ticketed work, delegate each ready ticket to a fresh subagent with only its assigned
scope and relevant spec context under ../dev-workflow/references/build-workers.md.
Small unticketed tasks stay inline; if subagents are unavailable, use the documented fallback.
A subagent implements/tests its assignment and returns evidence, without spawning
children, validating its status, changing the parent phase or initiating UAT.
The parent agent is the coordinator and owns integration, sequencing and verification.

## Silent implementation and repair loop

No routine chat updates, ticket-completion messages or continue prompts. Record
progress/evidence internally and continue until the whole candidate is prepared
for human UAT, or the integration rules permit a return to Shipping. A completed
slice, failed check or internal replan is not a user handoff.

1. Take a ready ticket after its dependencies are verified, or the next small-task
   slice. Record writer/worktree/branch/scope before edits and keep the parent
   outcome, active slice and completion checks current.
2. Implement the smallest complete outcome through affected layers/callers using
   the specified contracts, recovery behavior and real app components. Verify
   requirement-based examples and dependent behavior; add meaningful tests for
   nontrivial logic, including relevant failures. Tests must not merely reproduce
   the implementation. Show the original failure then the fix where practical;
   unobserved reproduction/red-green evidence remains unverified.
3. Diagnose failures, fix and rerun the original scenario plus affected checks.
   Use debug-feature as Build recovery for uncertain/repeated/broader failures or
   contradicted design. Research/replan technical corrections within authority;
   do not accumulate symptom patches, weaken criteria or request a new fix permit.
4. Inspect subagent results and integrate when needed. Only the coordinator marks
   validated after verifying acceptance on the integrated candidate, then releases
   dependants. Reopen affected tickets and invalidate stale evidence under ticket
   rules. Split outgrown deliverables through Planning; consequential product/scope
   changes return to Discussion. Reconcile spec, tickets, assignments and checks.
5. Repeat through all criteria and whole-task integration checks. Review connected
   code for correctness, security, data integrity and scope fidelity: everything
   requested, nothing unrequested, no partial implementation. Independent review
   is optional for a concrete concern; fix accepted findings through this loop.

## Verify before UAT

Apply ../dev-workflow/references/integration.md before final validation: fetch and
integrate the current target, assess combined behavior and rerun required gates.
For interface impact, follow ../dev-workflow/references/ui-verification.md for the
actual customer experience and design fidelity, including applicable device checks.
For browser-visible changes/CI failures, follow ../dev-workflow/references/browser-ci.md.
For database work, follow ../dev-workflow/references/database-release.md: isolated
tests, preserved applied migrations and no shared writes without their own authority.

Verify two kinds of evidence against the current spec: engineering checks establish
safe internal behavior/recovery; experience checks establish the agreed actions,
visible outcomes and absence of unwanted UI/disclosures. Neither matching a mockup
nor passing implementation-written tests alone establishes product correctness.
Fix in-scope discrepancies and repeat affected checks before the user handoff.
Unavailable checks stay unverified; do not label the candidate validated without
required evidence.

Interrupt only for an unresolved product/scope decision, missing permission/access,
no viable in-scope next approach, or explicit user pause. Investigate first, then
ask the precise question with evidence and a recommendation. If an execution limit
forces a stop, preserve the candidate and next action, state the actual limit and
do not imply background progress.

## Prepare acceptance

Reconcile UAT cases with the current spec and completed behavior; never substitute
what happened to be built for requested criteria. Prepare Tasks/<task-slug>/uat.md
under record rules with actual source/dirty diff, integrated target, artifact/build,
environment/setup, commands/results, durable evidence, limitations and device ownership.

For evidenced behavior-preserving post-acceptance integration, retain acceptance
under integration rules, set shipping and resume Shipping. Otherwise prepare the
running candidate/artifact, set awaiting-uat and continue to uat-feature. The first
user-facing handoff states what is ready, material limits and the first UAT case;
do not ask whether to start. Passing Build is not human acceptance or workflow completion.
