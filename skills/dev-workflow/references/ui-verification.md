# Conditional UI and device verification

Read the relevant sections during UI Planning, Build and UAT. Non-UI work uses
its actual artifact/service and checks; no simulator, scheme or screenshot is
required when inapplicable. Existing project design and platform skills govern.

## Planning and mockups

For interface impact, load [UI planning](ui-planning.md): delegate the bounded
design assignment using Impeccable, read the installed UI SDK docs, reuse the
project's actual controls/tokens, and reconcile the design with engineering.
Always cover mobile AND desktop. Open/render both in a browser, inspect the
screenshots and relevant interactions, fix observed quirks and recheck before
presenting the mockups. Missing browser verification is a blocker to a ready-for-
review claim, not permission to pass uninspected work to the user.

For SwiftUI, also load swiftui-pro and relevant platform/accessibility guidance;
preserve native conventions. A browser mockup is not native-runtime proof.

## Build craft and runtime checks

Before editing UI, load the assigned [UI contract](records.md#approved-ui-records)
and its frozen source/captures, not just the conversation or current preview.
Reuse or promote mockup code that already uses real app components where suitable;
replace fixture data and mock wiring with the planned implementation. Do not ship
decorative stand-ins or unwired controls as completed functionality.

Use Impeccable's applicable polish/harden guidance under [UI planning](ui-planning.md).
Reuse the named UI SDK/app components, tokens and interaction/presentation choices;
a hand-built replacement must have a documented capability gap. Before UAT,
render the actual candidate on mobile and desktop in the recorded states/setup,
compare against the approved captures and source, and preserve parity evidence.
Inspect dropdown icons, control alignment, copy case, spacing, responsive overlays
and meaningful states. Fix unexplained differences, rebuild and rerun affected
behavior/accessibility checks; functional tests alone do not prove visual parity.
Routine technical/visual repairs remain autonomous. A material design departure
returns only the affected decision to Planning/Discussion under existing authority,
without reopening approval for the entire Build or each ticket.

Existing Build authority covers technical/visual repairs; do not import a design
tool's extra approval/stop gates, asset generation, dependencies, redesign or
agent-tool exposure into the task. Its retry/render limits never lower required
verification. Keep the main agent's silent Build loop and human UAT unchanged.
Unslop remains available for an explicit cleanup request, not a second mandatory
and potentially conflicting craft pass. Never call unobserved renders verified.

For every iOS UI change:
1. Create a fresh task-owned simulator with `xcrun simctl`, required device/runtime
   and a task-specific name. Record UUID and creation ownership; never use a shared
   or pre-existing simulator. Worktrees do not isolate devices or runtime data.
2. Load `xcode-device-interaction`. When Xcode MCP is available, start a workspace-
   backed session targeting that exact UUID and verify the returned UUID before
   install/interaction. Fresh-build current source and install/launch using
   `DeviceInteractionInstallAndRun`; repeat after source changes. If unavailable
   or authorization declined, use the project's available build/install and
   interaction surface and record fallback/unchecked behavior.
3. Configure appearance, text size, accessibility, location and orientation as
   applicable. Prepare data via existing launch arguments/env, fixtures/debug
   seeds, UI automation or the normal path. Never alter product behavior merely
   to force a test state. Reusable seed support needs separate approved scope.
4. Exercise success/failure flows; use current hierarchy hit points, screenshots,
   app state and logs. Compare required states with mockups and repeat checks
   after meaningful corrections. Preserve evidence outside temporary sessions.
5. Prepare the first UAT state and expose the dedicated device in Simulator or
   Device Hub when available. Close idle MCP interaction sessions and verify the
   app stays open; relaunch the same candidate/state if session closure stops it.
   Keep the simulator for user UAT, not cleanup at normal Build handoff.

## UAT device continuity and cleanup

Confirm Build recorded workspace/scheme, candidate, UUID/ownership, environment,
state setup and visual evidence. Reuse its dedicated simulator and candidate.
If interaction is needed, load the device skill and target the recorded UUID.
Restore conditions/state through supported tools or the normal user path; do not
change product code to stage UAT. A closed interaction session alone is not stale.
A stale artifact or missing device returns to Build for preparation, validated
fresh candidate and fresh task-owned simulator; never substitute a shared device.

Keep the app available across individual UAT cases and recorded failures. Close
idle interaction sessions. At acceptance, or after failure review before edits/
rebuild, end remaining sessions and shut down/delete only the task-created
simulator by recorded UUID with `xcrun simctl`; record cleanup. If Build ends
without a UAT handoff, perform the same owned-device cleanup. Never delete a
shared/pre-existing device. If cleanup fails, report/retry and do not advance
to Shipping or a new Build with that failed cleanup unresolved.
