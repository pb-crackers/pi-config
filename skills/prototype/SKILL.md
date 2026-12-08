---
name: prototype
description: >
  Answer a bounded UI, interaction or logic question using an app-native preview
  or the smallest suitable experiment; choosing a direction is not Build approval.
---

# Prototype

Name the question, smallest useful experiment, exclusions and stopping point.
Use existing context; ask only about material ambiguity. One simple artifact is
usual, not a whole app or several unsolicited variants.

For an existing app, work in its actual source/routes/components in the task's
owned worktree. Follow ../dev-workflow/references/ui-planning.md: use the real shell,
navigation, styles, assets and surrounding workflow, not a reconstructed HTML outline.
Discussion/Planning may make bounded UI edits for review. Preserve settled decisions;
reuse the same preview and carry approved UI source into Build.

Use existing fixtures or task-scoped reversible simulation for unfinished behavior.
Keep simulation controls and reviewer explanations outside customer UI. No live data
writes, migrations or backend implementation merely to preview a screen. Record what
works and what is simulated; preserve secrets, accessibility and data-loss protections.

For logic/state questions, expose only transitions needed for the experiment;
experimental controls do not define customer UI. For explicitly requested comparisons,
read [UI-VARIANTS.md](UI-VARIANTS.md); name meaningful axes and use its picker only
when needed. Native apps use an actual platform preview. Standalone HTML is suitable
for a new app or explicitly requested throwaway exploration, not a substitute for an
existing app that cannot start. Investigate that blocker instead.

Run the preview, exercise relevant interactions, inspect mobile/desktop layouts and
fix observed quirks before presentation. Use a small check for nontrivial logic, not
unrelated suites. If observation tools are unavailable, identify the unverified work;
code execution alone is not visual evidence. Follow the UI reference for owned server/
device lifetime, a working entry URL or native equivalent, and exact source identity.

Present the result, limits and unresolved choice, then wait for feedback instead of
expanding the demo. Record the user's verdict in the current task/spec/UI contract;
replace superseded active decisions and retain history. A direction choice is not
permission for full production implementation or merge. Add fidelity only to resolve
remaining uncertainty. Preserve approved source and acceptance evidence; remove only
unneeded task-owned throwaway work after useful decisions are recorded. Do not create
archival branches or extra documents by default.
