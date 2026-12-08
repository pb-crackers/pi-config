---
name: agentation
description: >
  Add or use development-only Agentation visual feedback in a selected React app,
  connecting scoped browser annotations to the agent or using clipboard feedback.
---

# Agentation

Use for feedback on the actual running app, not a replacement for UI design approval
or runtime acceptance. Follow the task's spec, UI contract and worktree ownership.
Integrate only the selected app; do not install toolbar packages globally or roll out
to other projects.
React 18+ and desktop browser interaction are required; native/non-React work uses its
supported feedback path instead.

## Set up and prove delivery

Read current [installation](https://www.agentation.com/install) and
[MCP documentation](https://www.agentation.com/mcp), checking the selected package version.
Add the Agentation dev dependency and client component using the app's package manager,
framework boundary and development-only guard. It must not appear in production UI.
Use existing components/styles; do not create a second app or expose live product actions.

Prefer a verified host-supported connection to agentation-mcp, with the toolbar endpoint
pointing to its owned loopback HTTP service. Registering MCP alone does not configure the
browser component. Inspect the host's actual tools/bridge before configuring it: do not
assume all Pi versions offer the same MCP support or copy Claude-specific commands
into Pi/Codex settings. Pi 1.8 supports built-in MCP: read its installed docs/mcp.md,
use project-local configuration (pi mcp add -l), respect project trust, then /reload
after external changes. Resolve the selected app's installed agentation-mcp executable
and owned HTTP port; match that port in the React component endpoint. Do not use the
Claude-specific init wizard or overwrite unrelated host settings. Older/other hosts
need a verified supported route; new extensions/configuration require explicit scope.
Otherwise use Copy in the toolbar and paste its structured feedback into the current
agent conversation. Clipboard needs no MCP bridge.

Record app origin, task, worktree, annotation session and service/process ownership; use
separate ports/session routing for concurrent tasks. Prove one end-to-end annotation:
browser note → correct agent session reads it → targeted fix → observed browser check →
resolve with a summary. A successful doctor command alone does not prove this round trip.
Keep data local unless a different endpoint/integration is explicitly authorized.

## Handle feedback

Read only annotations for the assigned app/task/session. Inspect the identified component,
source context, surrounding UI and comment; ask the parent about consequential ambiguity.
Acknowledge actionable feedback, make the smallest scoped change, verify the affected
interaction/layout in the browser, then resolve with evidence/summary. Unsupported or
unverified work stays unresolved with the reason. Do not erase feedback to claim success.
Batch independent notes when useful, preserving their identity and dispositions.

No silent product expansion, new backend states in UI, independent approval or automatic
merge. Annotation resolution does not approve a whole design; record the user's explicit
UI decision separately. During autonomous Build/testing, routine fixes remain silent and
consequential changes appear in the final report; materially changed UI needs user approval.
Watch only when requested or part of recorded task authority, only while an actual live
agent route exists; no indefinite polling or claim of background progress after exit.

Keep the app and needed annotation service available through the review window. Before
cleanup preserve useful feedback/decisions in canonical task records, then stop only owned
unneeded services. Verify production build exclusion and record untested host/device limits.
