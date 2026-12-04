# Conditional UI and device verification

Read the relevant sections during UI Discussion/Planning, Build and UAT. Non-UI
work uses its actual artifact/service and checks. Existing project design and
platform skills govern.

## Planning and mockups

For interface impact, follow [UI planning](ui-planning.md): use exploratory HTML
when needed in Discussion, then reuse/refine it in Planning. Deliver standalone
interactive local HTML matching actual app components and the design system. Open them directly in the browser, check mobile and desktop layouts
and important controls in the actual page/workflow context, including its shell,
surrounding content and entry/result states. Reject isolated feature-control demos
unless explicitly requested. Fix observed quirks, then provide HTML links for review.
No mockup server.

For SwiftUI, also load swiftui-pro and relevant platform/accessibility guidance;
preserve native conventions. A browser mockup is not native-runtime proof.

## Build craft and runtime checks

Before editing UI, read the current spec, assigned [UI contract](records.md#approved-ui-records)
and exact approved HTML revision. Reconcile stale or conflicting instructions before
implementation. Use the mapped production components, SDK behavior and tokens. Replace simulated actions and fixture data
with the planned functionality; do not ship mock controls as production components.

Before UAT, compare the running feature with the approved HTML and UI contract
at the recorded mobile/desktop sizes and states. Preserve the agreed craft,
character, actions and outcomes, including hierarchy, spacing/density, composition,
brand elements and control details.

Review the complete interaction's copy and behavior. Remove repeated meaning,
unnecessary headings and implementation commentary. Challenge added messages,
controls and screens against the agreed actions, outcomes and explicit presentation
decisions in the current spec. Handle engineering failures as planned; they do not
automatically justify new UI. Visual similarity to a mockup alone does not establish
that an interaction belongs.

Exercise consequential failure paths. Verify automatic handling, the agreed
fallback, accurate reporting of primary outcomes, and absence of unintended
interruptions or disclosures. Add focused behavioral checks where regressions
could expose internal activity or obstruct the primary action.

Fix in-scope defects and repeat affected checks; functional tests alone do not
establish design fidelity. Routine technical/visual repairs remain autonomous. A material design departure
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
