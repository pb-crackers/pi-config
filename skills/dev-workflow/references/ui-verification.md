# UI and device verification

Read applicable sections during Discussion/Planning, Build and agent acceptance.
Non-UI work uses its actual artifact/service. Project design and platform skills govern.

## Preview and approved target

Follow [UI planning](ui-planning.md): preview the actual existing app in its isolated
worktree, refine it across Discussion/Planning and obtain user approval for new/materially
changed UI. Inspect mobile/desktop and important interactions before presenting. Do not
substitute standalone HTML or an outline of the app when the actual app cannot start.
Native work uses its actual runtime; for SwiftUI load swiftui-pro and platform/accessibility
guidance. A browser rendering cannot prove native behavior.

Before Build edits, read the current spec and assigned [UI contract](records.md#approved-ui-records),
including exact approved app-source identity and simulation limits. Reconcile stale or
conflicting instructions. Extend the same UI using mapped components, SDK behavior and
tokens; replace fixtures/simulated actions with planned functionality. Do not ship mock
controls or reviewer tooling as customer features.

## Runtime acceptance and repairs

Compare the actual running candidate against the approved UI at recorded mobile/desktop
sizes and interactive states. Verify hierarchy, spacing/density, composition, brand assets,
actions, copy and control details. Test behavior as well as appearance: matching an approved
preview is not proof the feature works. Static review and functional tests alone do not
establish visual fidelity.

Review the complete interaction for repeated meaning, extra headings, filler and implementation
commentary. Check messages/controls/screens against agreed actions, outcomes and disclosures.
Exercise consequential failures: automatic handling, accurate primary outcomes, planned fallback
and absence of unintended interruptions or disclosures. Add focused regression checks when
internal activity might leak or obstruct the primary action. Backend branches do not each
justify a UI state.

Repair in-scope discrepancies silently and repeat affected checks under existing authority.
Material design departures return only the affected decision for user approval, not a fresh
permission request for the whole Build. Record consequential behavior adjustments for the final
report. Do not lower criteria or import a design tool's extra gates, scope, dependencies or
render/retry budgets. Unslop is available for explicit cleanup, not another mandatory craft
pass. Unobserved rendering or blocked access remains unverified.

## iOS runtime and review continuity

1. Create a fresh task-owned simulator using xcrun simctl with required runtime/device and
   a task-specific name. Record UUID/ownership; never borrow a shared/pre-existing simulator.
2. Load xcode-device-interaction. If Xcode MCP is available, start a workspace-backed session
   targeting that UUID and verify the returned identity before install/interaction. Fresh-build
   current source and install/launch through DeviceInteractionInstallAndRun; repeat after source
   changes. Otherwise use supported project build/install/interaction tools and record unchecked
   behavior. No tool fallback grants new permission.
3. Configure appearance, text size, accessibility, location/orientation as applicable. Use existing
   launch arguments, fixtures/seeds, automation or normal paths. Do not change product behavior
   merely to stage a test; reusable seed infrastructure needs its own approved scope.
4. Exercise agreed success/failure scenarios using current hierarchy hit points, screenshots,
   app state and logs. Preserve evidence outside temporary interaction sessions. Compare with the
   approved native preview and repeat affected checks after repairs.
5. Keep the verified candidate available on the owned device for the final merge-review window.
   Record workspace/scheme, source/artifact, UUID, environment, start state and entry instructions.
   Expose the device through Simulator/Device Hub when available. Close idle interaction sessions
   and verify the app remains open; relaunch the same candidate/state if closure stops it.

Reuse the recorded task-owned simulator when valid. Rebuild/reinstall changed source, retaining
attempt/candidate history. Restore test conditions through supported tools or normal paths. A stale
candidate/device returns to Build preparation; never substitute another task's device or call an
old render current. If a replacement is needed, preserve evidence and clean only the obsolete
owned device before recording its fresh replacement.

## Final review and cleanup

Before requesting merge approval, verify the live local URL or native equivalent opens the
relevant starting page/state and matches the tested PR candidate. Provide setup instructions
without credentials in records. Keep required app servers/devices available while the user reviews;
agent acceptance passing is not a reason to remove the preview. Track command, port/process or
UUID, worktree, source identity, environment and recovery setup under record rules.

After review/merge, cancellation or a genuine abandoned run, stop/delete only task-owned resources
that nothing still needs, preserving evidence first. For iOS, end remaining sessions and shut down/
delete only recorded owned UUIDs. Never delete shared/pre-existing devices or kill another task's
server. Record failed cleanup and pending actions explicitly. Do not block an in-scope repair merely
because the still-needed review preview remains open; coordinate exclusive runtime ownership.
