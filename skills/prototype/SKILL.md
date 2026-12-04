---
name: prototype
description: >
  Answer a specific UI, interaction or logic question with the smallest throwaway
  prototype. Use for mockups or comparing directions, not production implementation.
---

# Prototype

Name the question, smallest useful artifact, exclusions and stopping point. Use
existing context; ask only about material ambiguity. A generic prototype request
means one simple artifact, not a whole app or several unsolicited variants.

## Choose the experiment

- **UI direction:** show the change in its actual page/workflow with representative
  shell, navigation, neighboring content and realistic data. Include the opening
  action and page beneath a dialog, relevant interactions and resulting experience.
  Surroundings need not all work. Use an isolated component only when requested.
- **Logic/state:** let the relevant transitions or edge cases be exercised. Technical
  experiment controls explain the experiment; they do not define customer-facing UI.
- **Compare directions:** read [UI-VARIANTS.md](UI-VARIANTS.md) and use its existing
  picker only for requested comparisons. Name each option's meaningful design axis;
  color changes alone are not distinct directions.

## Build and check the artifact

1. Read the relevant product decisions, app vocabulary, design system, assets and
   actual component styling/behavior. Within dev-workflow, follow its UI-planning
   guidance, use the applicable design/SDK skills and reuse the task's existing HTML
   rather than starting a competing design. Explore unresolved choices explicitly;
   do not silently replace settled decisions.
2. Deliver UI as local HTML files with local CSS/JS/assets, opened directly without
   a server or network dependency. Reproduce actual app components and make the
   interactions needed to answer the question clickable. No app scaffolding or new
   dependencies. Use mock/in-memory data; real authentication, backend services,
   persistence or migrations require explicit experimental scope and authorization.
3. Keep artifacts separate from production code; production must never import them.
   Use the task's recorded worktree and link the artifact from its record. A standalone
   artifact outside a repository needs no branch. Do not weaken secrets handling,
   accessibility or data-loss protections for an experiment.
4. Keep reviewer explanations, simulation controls and mocked/excluded behavior
   outside the customer UI. Preserve keyboard access, readable labels and applicable
   reduced motion. Build only the fidelity needed to answer the question.
5. Open the HTML in a browser, exercise meaningful interactions and fix observed
   quirks before presenting. For app UI, check both mobile and desktop in actual
   page context. Use a small assert/check for nontrivial logic, not unrelated suites.
   Provide the local entry file(s), what to try and material simulation limits.

If observation tools are unavailable, perform available checks and identify what
remains unverified. Code execution alone is not visual evidence. Leave a verdict
pending when the question depends on missing observations.

## Capture the decision and stop

Present the result, limits and unresolved choice; wait for feedback rather than
expanding the demo. Record the user's verdict in the current task/spec, replacing
superseded active decisions and preserving history. Add fidelity only to resolve
remaining uncertainty; carry approved HTML into Planning and Build's UI contract.

Choosing a direction alone does not authorize production implementation. Integrate
only on request or under an approved implementation plan. Preserve required mockups
and acceptance evidence. Remove only task-owned throwaway artifacts after useful
decisions are recorded and nothing still needs them, unless asked to retain them.
Do not create archival branches or extra documents by default.
