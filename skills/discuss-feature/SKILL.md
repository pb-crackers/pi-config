---
name: discuss-feature
description: >
  Resolve product grey areas through conversation and exploratory mockups,
  producing a confirmed experience specification for engineering Planning.
---

# Discuss Feature

Follow dev-workflow's preflight, records and authority rules. Read the request,
selected task, prior decisions, applicable RCA and enough existing product/code
context to understand the experience. Bounded app-native UI previews may edit UI
source under the shared UI-planning rules; do not build the full backend or mutate
live data merely to explore a design.
For recorded --auto, follow its procedure instead of the normal interview and
confirmation below; preserve existing scope and escalate consequential uncertainty.

## Understand the intent and grey areas

Treat a short request as intake. Briefly reflect the emerging intent, distinguishing
what the user stated from your interpretation. Keep a lightweight record of settled
answers and consequential open questions in the current task so follow-ups survive
interruptions; it is not a mandatory questionnaire. Help them articulate what they
want before settling on a solution. Identify missing or conflicting choices that
could materially change behavior, appearance, scope or consequences; distinguish
settled requirements, open decisions and explicit agent discretion. Reuse prior
answers and diagnosed expected behavior; investigate facts yourself.

Before drafting a confirmed brief, interview for the consequential gaps in the
request. Ask the next useful question, wait for the answer, then probe what it
changes or leaves unclear. Work through concrete normal and consequential exception
scenarios: who does what, what should happen, what must remain true, and which
outcomes are unacceptable. Do not turn the intake prompt into a polished spec and
ask for blanket approval. A summary plus “Does this scope look right?” does not
resolve unanswered choices.
A specific, already-defined change may need only confirmation; do not manufacture
questions or require a fixed interview length. For uncertain work, investigate which
unanswered expectations could materially change the experience or engineering:
real usage/timing, operating conditions, data/privacy, dependencies, growth/cost,
or failures requiring action. These are conditional lenses, not a questionnaire.
Ask about actual use and consequences the user can describe, not arbitrary
technical numbers or a choice of SQL types. Where it matters, establish expected
volume/overlap, acceptable waiting and recovery, data access/retention and
freshness/consistency, and what unrecovered failures require human action, by whom
and how urgently. Establish the operating need before proposing an alert channel;
its existence is a fact to inspect, not an assumption. Explain why an answer affects the outcome;
follow vague or conflicting answers until resolved or explicitly delegated. Do not
silently turn an assumed limit into architecture. Discover facts yourself; leave
technical unknowns a Planning investigation path.

## Resolve them together

Draw out what the user imagines, dislikes, prioritizes and wants someone to
experience. Use open questions for unclear intent; concrete examples, alternatives
or a recommendation can help them think without limiting the answer to your options.
Suggestions remain possibilities until agreed or delegated; agreement on one point
does not approve an inferred whole feature. Reflect the emerging experience in chat,
including appearance/feel, and check your interpretation. Documents, backend branches
or a screen inventory cannot substitute for the conversation.

When visual or interaction choices need exploration, use the actual app's routes,
components and styling in the owned worktree under shared UI-planning rules. Inspect
mobile/desktop before giving the user its running entry link and simulation limits.
Do not substitute a reconstructed shell. Carry this implementation into Planning;
UI approval is explicit and does not approve the engineering plan. Investigate enough
to compare realistic options; detailed codebase/reuse/pitfall research belongs
in Planning. Do not choose consequential product behavior merely to finish a mockup.

If the request grows, distinguish a clarification from a separate capability.
Agree which outcomes belong now; split distinct tasks under the record rules.
Replace affected current decisions, preserving superseded material as history;
do not leave competing active instructions or silently widen the task.

## Confirm the product spec

Write the selected task's current spec as an assignment to Planning, not a chat
transcript or retrospective. State the confirmed outcome/experience, scope and
exclusions, concrete scenarios and observable success, invariants and operating
expectations, experience/copy decisions and applicable app-preview links. Distinguish
confirmed decisions, delegated choices, observed evidence and hypotheses.

Direct Planning to investigate the remaining engineering questions: name relevant
code/evidence to inspect, options to compare or behavior/cost to measure, decision
criteria, required outputs and the next approval/stop point. Do not prescribe an
unresearched solution as a requirement. Link precise authoritative evidence; large
investigations may use detailed linked briefs, while small changes stay small.
This is the next agent's instructions without this chat, not another competing spec.

Walk through the outcome and important decisions briefly in chat; let the user
correct your understanding without opening documents. Check whether consequential
gaps remain before requesting confirmation; writing the assignment cannot resolve
them on the user's behalf.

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
