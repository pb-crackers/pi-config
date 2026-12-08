---
name: debug-feature
description: >
  Diagnose reported bugs or uncertain Build failures with evidence, then route
  corrections through the spec-driven workflow under existing authority.
---

# Debug Feature

Identify the entry: user-reported bug or internal Build/agent-acceptance recovery.
Read the symptom, current spec/expected behavior, actual candidate, relevant tickets
and previous attempts. Follow ../dev-workflow/references/records.md; preserve the
task/report identity and matching queue. Selected standalone bugs expand into
canonical bug records; feature QA failures remain attached to their task. Ask only
for necessary facts that cannot be found through investigation.

## Establish cause and impact

Set debugging and refresh Current state. Reproduce expected versus actual behavior
where possible. Trace the affected flow, callers, contracts, dependencies and state.
Distinguish a defect from changed requirements, a stale candidate, setup problems
or missing access. Mark uncertain explanations as hypotheses; failed reproduction
or weak evidence does not establish a root cause.

Test predictions that distinguish plausible causes, changing one variable at a time.
Use targeted removable instrumentation without exposing secrets; measure performance
before changing it. Repeated failures, multiple affected flows or contradicted
assumptions warrant broader research/design reassessment. A clear local defect
needs a short diagnosis and regression check, not a mandatory architecture review.

Record the symptom, supported cause/evidence, affected criteria/flows, failed
assumptions, smallest correction direction, validation and invalidated tickets/evidence.
Include the next route and authority source. If recovery behavior is faulty, assess
the underlying handling before proposing a new customer-facing error or retry control;
changes to the agreed experience belong in Discussion. Preserve useful code and
remove temporary instrumentation after validation. Diagnose here; implement in Build.
Do not commit during diagnosis.

## Resume the appropriate workflow

- **Reported bug:** after RCA set discussing and use discuss-feature to confirm the
  intended correction and boundaries. Continue through Planning/tickets → Build →
  UAT, carrying evidence forward and reusing settled behavior. This is the normal
  bug-fix workflow, not a separate fix-permission ceremony.
- **Build/agent-acceptance recovery:** return a bounded correction to Build. Technical design flaws
  use Planning to revise affected contracts/tickets/checks, then resume Build under
  existing authority without a progress handoff or new approval request. Only an
  unresolved product/scope decision returns to Discussion.
- **Setup/candidate issue:** restore preparation and revalidate within authority;
  seek missing access rather than changing product behavior to conceal the issue.
- **No viable evidence-backed next step:** preserve findings and report the exact
  user-dependent blocker. Do not repeat the same ineffective patch indefinitely.

Before continuing, update Current state with the route, findings and next action.
Reconcile affected spec sections, tickets, subagent assignments and checks when the
correction changes their instructions. Build reruns the original scenario and
relevant dependent checks, refreshes material implementation-review evidence and
continues to agent acceptance. Preserve user reports verbatim; verify repairs in the
actual app without requiring the user to run tests. New/material UI and product
choices still need approval, and no test outcome grants merge authority.
