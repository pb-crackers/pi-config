---
name: discuss-feature
description: >
  Resolve product grey areas through conversation and exploratory mockups,
  producing a confirmed experience specification for engineering Planning.
---

# Discuss Feature

Follow dev-workflow's preflight, records and authority rules. Read the request,
selected task, prior decisions, applicable RCA and enough existing product/code
context to understand the experience. Do not implement production changes here.
For recorded --auto, follow its procedure instead of the normal interview and
confirmation below; preserve existing scope and escalate consequential uncertainty.

## Understand the intent and grey areas

Treat a short request as intake. Briefly reflect the emerging intent, distinguishing
what the user stated from your interpretation. Help them articulate what they
want before settling on a solution. Identify missing or conflicting choices that
could materially change behavior, appearance, scope or consequences; distinguish
settled requirements, open decisions and explicit agent discretion. Reuse prior
answers and diagnosed expected behavior; investigate facts yourself.

Make the consequential grey areas visible in chat before asking for scope approval.
A summary plus “Does this scope look right?” does not resolve unanswered choices.
A specific, already-defined change may need only confirmation; do not manufacture
questions or require a fixed interview length.

## Resolve them together

Draw out the user's perspective: what they imagine, dislike, prioritize, and
want someone to experience. Ask the next useful question directly in conversation,
wait, and follow their answer rather than completing a fixed questionnaire.
Use open questions when intent is unclear; offer concrete examples, alternatives
or a recommendation when they help the user think. Keep room for an answer outside
your options. Suggestions are possibilities, not requirements until agreed or
delegated; agreement on one point does not approve an inferred whole feature.

Explore actions, outcomes, appearance/feel and consequential exceptions. Reflect
what is becoming clear and check your interpretation as needed. Keep the developing
experience visible in chat; do not substitute documents, backend branches or a
screen inventory for the conversation. Help the user create the intended experience,
not merely approve your first proposed solution.

When words leave visual or interaction intent unclear, use a bounded prototype
or interactive local HTML mockup in the actual app context. Follow the shared
UI-planning artifact/browser rules; this is experience exploration, not engineering
sign-off. Carry the same artifact into Planning for refinement. Investigate enough
to compare realistic options; detailed codebase/reuse/pitfall research belongs
in Planning. Do not choose consequential product behavior merely to finish a mockup.

If the request grows, distinguish a clarification from a separate capability.
Agree which outcomes belong now; split distinct tasks under the record rules.
Replace affected current decisions, preserving superseded material as history;
do not leave competing active instructions or silently widen the task.

## Confirm the product spec

Update the selected task's one current spec with agreed behavior, scope, examples,
experience/copy decisions, applicable mockup links, observable success criteria,
explicit agent discretion and unresolved engineering questions. Share a concise
walkthrough in chat so the user can correct it without opening the record.

Ready means consequential product choices are resolved or explicitly delegated,
and the intended experience is clear enough to engineer without inventing it.
Technical unknowns may proceed with a Planning investigation path. Respect an
explicit request to skip exploration without disguising unresolved choices as
confirmed requirements.

Ask the user to confirm the product understanding. On confirmation, set planning
and continue to plan-feature; corrections remain discussing. Record an explicit
pause without advancing. When Planning exposes a product decision, reopen only
that decision, reconcile the same spec/artifact, and resume Planning. The existing
authority and task/group transition rules still apply.
