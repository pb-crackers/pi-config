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

## Interview to define the experience

Treat the initial request as intake, not a complete specification. A short
request or apparently small implementation does not establish that the
product decisions are settled.

Identify the consequential missing choices before proposing confirmation.
Trace how the capability starts, how someone uses it, what changes over
time, and how it ends. Explore relevant normal and exceptional situations
that could change the intended experience, scope, privacy or consequences.
Where material, establish real usage/overlap, acceptable waiting and recovery,
data access/retention/freshness, and failures requiring human action and urgency;
inspect whether an operating channel exists rather than assuming one.

Ask concrete questions, wait for answers, and follow up on what those
answers expose. Use examples, alternatives and recommendations to help
the user articulate their intent. Suggestions remain proposals until
confirmed or explicitly delegated.

Do not replace this interview with code investigation, a document, a
summary followed by “Does that match?”, or a list of assumptions.
Investigate existing facts yourself; ask the user about intended behavior.
Technical implementation choices belong in Planning unless they expose
a product decision.

Reuse requirements already stated or established. Do not manufacture
questions or impose a minimum number of exchanges. The stopping condition
is resolved consequential choices, not elapsed time or question count.

When the intended interaction is difficult to describe, explore it together
using the actual app under the shared UI-preview rules. Inspect mobile/desktop
before sharing its running entry link and simulation limits. Record what was
agreed and what remains provisional; carry the app implementation into Planning.
Product confirmation and UI approval remain separate.

If the request grows, agree which outcomes belong now and split distinct tasks
under the record rules. Replace superseded active decisions while retaining
history; do not silently widen the task or leave competing instructions.

## Write the product specification

Write the Discussion deliverable to Tasks/<task-slug>/spec.md.
Keep Tasks/<task-slug>.md as the short status/index linking to it. Resume existing
layouts through the record rules; do not move an active task without scope.

The specification must let a fresh Planning agent understand the intended
product without reconstructing this conversation. Include:

- Intended outcome, included behavior and explicit exclusions.
- The experience from entry through completion, with concrete actions
  and observable outcomes.
- Relevant lifecycle cases discussed: changes, incomplete information,
  interruptions, access or ending/revoking the capability.
- Confirmed decisions and constraints, separately identified delegated
  choices, and genuinely unresolved questions.
- Observable acceptance examples that distinguish correct behavior
  from a plausible but unwanted implementation.
- Direct instructions for Planning: what existing behavior/code to
  inspect, what questions to investigate, what must be preserved,
  what outputs are required and where approval is needed.

Use the user's actual answers. Do not invent decisions to fill headings.
Record existing behavior as evidence, not automatically as a requirement.
Technical unknowns may remain as explicit Planning investigations;
consequential product choices must be resolved or explicitly delegated.
Keep settled answers and consequential open questions current as Discussion
progresses so interruptions do not lose them.

Scale the detail to the work. A list of feature labels or a short chat
summary is insufficient when the next agent would still have to invent
important behavior.

## Confirm and hand off

Before requesting confirmation, read spec.md as the next agent would.
Check whether it explains the experience, distinguishes agreed decisions
from uncertainty, and supplies observable acceptance and Planning
instructions. Resolve consequential gaps through conversation.

Briefly repeat the intended experience and important decisions in chat,
then request confirmation. The user should not need to open the document
to understand what they are confirming.

A “yes” confirms the scope actually presented; it does not settle
unmentioned choices. If consequential product questions remain, continue
Discussion rather than advancing with a promise to decide them later.

Move to Planning only when the product understanding is confirmed and
spec.md faithfully records the resolved requirements and handoff.
Update the task index to link the spec and identify the next action.
Corrections remain discussing; record an explicit pause without advancing.
When Planning exposes a product decision, reopen only that decision, reconcile
the same spec, and resume Planning under existing authority.
