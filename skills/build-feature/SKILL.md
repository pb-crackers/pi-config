---
name: build-feature
description: >
  Silently implement and repair the approved spec through its tickets, obtain
  independent implementation review, then continue to agent acceptance.
---

# Build Feature

Follow dev-workflow's preflight, records and authority rules. Require the reconciled
spec, ready plan and recorded Build authorization. Set building; read the current
spec/criteria and engineering plan through the task index (spec.md and plan.md
for new work), assigned tickets, decisions, project instructions and actual diff.
Verify the ticket and linked artifact revisions agree with the current spec before
editing; reconcile stale assignments rather than building superseded decisions.
Use the owned worktree and Ponytail full. Treat the ticket and exact active links
as executable instructions; missing consequential design returns to Planning,
not an improvised interpretation. Apply ../dev-workflow/references/code-design.md
to code changes and ../dev-workflow/references/data-design.md to data-system changes;
database design must
follow its hard JSONB policy. Carry applicable decisions into worker assignments.

For ticketed work, delegate each ready ticket to a fresh subagent with only its assigned
scope and relevant spec context under ../dev-workflow/references/build-workers.md.
Small unticketed tasks stay inline; if subagents are unavailable, use the documented fallback.
A subagent implements/tests its assignment and returns evidence, without spawning
children, validating its status, changing the parent phase or initiating UAT.
The parent agent is the coordinator and owns integration, sequencing and verification.
If a worker times out, immediately resume its ticket from preserved progress
under the worker recovery rules. Continue silently under existing Build authority.

## Silent implementation and repair loop

No routine chat updates, ticket-completion messages or continue prompts. Record
progress/evidence internally and continue through whole-candidate review and agent
acceptance to Shipping's final merge-review package. A completed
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
   requested, nothing unrequested, no partial implementation. Then obtain the
   independent implementation review below and fix supported findings through this loop.

For recorded --supervised, follow ../dev-workflow/references/supervision.md after
major implementation/investigation milestones, a proposed direction change or
readiness handoff. Send actual candidate/artifact identities, observed evidence,
remaining findings and proposed next action. Resolve scoped directions silently
within existing authority; supervision does not replace independent review.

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
Fix in-scope discrepancies and repeat affected checks before acceptance testing.
Unavailable checks stay unverified; do not label the candidate validated without
required evidence.

Interrupt only for an unresolved product/scope decision, missing permission/access,
no viable in-scope next approach, or explicit user pause. Investigate first, then
ask the precise question with evidence and a recommendation. If an execution limit
forces a stop, preserve the candidate and next action, state the actual limit and
do not imply background progress.

## Independent review, then agent acceptance

After own checks and current-target integration, delegate a fresh read-only subagent
under ../dev-workflow/references/build-review.md. Supply exact paths/sections for
the task index, full active product spec and engineering plan (spec.md and plan.md
for new work), tickets/, approved UI/source snapshot, actual integrated code/base/
candidate/dirty diff and test evidence. Include applicable data/code policy paths
and actual query/caller evidence for database changes. It inspects the
artifacts and connected code; ticket status or your completion summary is not proof.
The parent verifies findings, fixes supported gaps or records evidence-backed
rejections, reruns affected checks and obtains focused follow-up on material fixes.
Record reviewer/candidate/findings/dispositions in existing task/ticket records.
Missing review is an unmet check; no fake independent pass or user handoff for a
routine finding. Revisit affected review evidence after material later changes.

Reconcile acceptance cases with the current spec, not just implemented behavior.
Prepare Tasks/<task-slug>/uat.md with actual source/dirty diff, integrated target,
artifact/build, environment/setup, observed commands/results, limits and preview
ownership. Give acceptance an executable continuation: cases to run against that
candidate, known unresolved observations, expected evidence and permitted next step.
Separate recommendations from observed results and authority. Keep the running app
available for acceptance and later merge review.
Set awaiting-uat and continue silently to uat-feature. Behavior-preserving refreshes
may retain acceptance under integration rules and return to Shipping, with affected
review/check evidence refreshed. Passing Build/review is not runtime acceptance,
UI approval, merge permission or workflow completion.
