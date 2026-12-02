---
name: prototype
description: >
  Answer a specific UI, interaction, or logic/state design question with the
  smallest throwaway prototype. Use for quick mockups, behaviour exploration,
  or comparing UI directions; production implementation requires separate scope.
---

# Prototype

A prototype answers a question. Start by naming that question, the smallest
artifact that can answer it, what is excluded, and when to stop. Use the request
and existing context; ask only if a material ambiguity remains. A request for
"a prototype" defaults to one simple artifact, not a whole app or three variants.

## Choose the experiment

- **One UI direction:** render the proposed change within the actual page/workflow:
  representative shell, navigation, neighboring content and realistic data. Show
  the opening action/page beneath a dialog, or the surrounding section for an
  inline change, plus relevant resulting states. Surroundings need not be fully
  functional. Isolated components are appropriate only when explicitly requested;
  smallest useful must retain enough context to evaluate the experience.
- **Logic or state:** show relevant state and let the user trigger the transitions
  or edge cases being explored. A single HTML file with buttons often suffices.
- **Compare UI directions:** read [UI-VARIANTS.md](UI-VARIANTS.md) for distinct
  directions and the existing picker. Do not load or build a picker for a single
  artifact. Name the axis each option explores; colour changes alone are not
  distinct directions.

## Build the smallest useful artifact

1. Read enough project context to use its vocabulary, design tokens and existing
   tools. UI mockups use local HTML files with local CSS/JS/assets, opened directly
   in the browser without a server or network dependency. Reproduce actual app
   component styling and relevant behavior; do not scaffold an application or add
   dependencies. Within dev-workflow, follow its UI-planning rules for context,
   mobile/desktop review and interactive HTML delivery.
2. Use mock/in-memory data by default. No real authentication, backend services,
   persistence or production migrations unless that dependency is the explicit
   subject of the experiment and authorized. A prototype is not a reason to
   weaken secrets handling, accessibility or data-loss protections.
3. Keep it visibly separate from production code. In dev-workflow use the task's
   recorded worktree and link the artifact from its task record; do not create
   another worktree just for a phase change. An outside-repository standalone
   artifact needs no branch. Never let production import the prototype.
4. State which interactions work and which are mocked or excluded. Preserve
   basic keyboard access, readable labels and reduced-motion behaviour when
   relevant. Polish only what the question requires; omit unrelated flows,
   configuration, abstractions and production hardening.
5. Open/run it, exercise the relevant interactions and inspect the resulting
   state. For feature UI, verify the change can be evaluated in its actual page
   context, not just as a control on a blank canvas. Use a small assert/check for nontrivial logic; skip unrelated test
   suites. Give the user a file or URL and the exact experiment to try.

If browser/rendering tools are unavailable, run available logic checks and
provide the artifact for user inspection. State that visual rendering, keyboard
interaction, and other unobserved behaviour remain unverified; code execution
alone is not visual evidence. If the question requires those observations,
leave its verdict pending rather than declaring the experiment validated.

## Stop, capture, and integrate

Stop once the artifact can answer the question. Present the result, limitations
and unresolved decision, then wait for feedback rather than expanding the demo.
Record the user's verdict and any resulting requirements in the existing task.
If more fidelity is needed, add only what resolves the remaining uncertainty.

Choosing a direction does not authorize production implementation by itself.
Integrate only when the user requests it or an approved implementation plan
already covers it. Keep required plan mockups and acceptance evidence; remove
only task-owned throwaway artifacts once their useful decisions are preserved
and no longer needed, unless the user asks to retain them. Do not create archival
branches or extra documentation by default.
