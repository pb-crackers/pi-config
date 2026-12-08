# App-native UI exploration and planning

Load for UI/interaction work. Discussion explores consequential experience questions;
Planning reconciles that direction with engineering. Use one current spec and preview,
not independent designs. New/materially changed UI needs user approval before autonomous
Build, including --auto; neither test results nor cleared annotations imply UI approval.

## Design authority and component foundation

Find the app's design entry point, tokens, shared controls, real adjacent screens and
component gallery. Use design.md/DESIGN.md or an equivalent documented system; a missing
filename does not authorize a redesign or duplicate system. For a genuinely new app,
agree a small foundation first. Keep shared rules canonical and link task-specific choices.

Use the established type, spacing/density, palette, control/icon, responsive and copy-case
conventions. Default English headings/buttons/menu actions to Title Case unless project
policy differs; prose, user content and localized text keep their conventions. Write
intended strings rather than CSS text-transform shortcuts.

For web UI, prefer app-styled wrappers and installed UI SDK primitives. Check package/
lockfile identity, load ../../ui-sdk/SKILL.md, read matching-version llms.txt and relevant
component/styling/popup docs. Name actual wrappers, props, states and tokens. Use supported
responsive presentation such as presentation="auto" where suitable, testing both viewport
and touch behavior. Check SDK chevrons/heights before custom CSS; one control owns its arrow.
Document a real capability gap before hand-building behavior. An established alternative
foundation or native platform must not be forced into a dependency rewrite.

When newer SDK features materially improve the interaction, research release notes and
offer the benefit, compatibility cost and verification scope. Do not silently upgrade or
make latest a prerequisite. New dependencies remain explicit plan decisions, including
any needed for preview tooling.

## Bounded design subagent

Assign a fresh subagent one coherent surface/flow and provide the current spec, settled
choices, experience question, relevant engineering constraints, actual routes/components,
brand assets/mascot, strong adjacent examples, owned worktree, preview entry and checks.
Distinguish agreed visible actions/outcomes from internal recovery: a backend condition is
context, not a requirement to draw another UI state. The subagent loads ../../impeccable/SKILL.md
and applicable design/SDK references; the parent need not ingest every playbook.

A preview writer owns its checkout exclusively under [working-copy rules](working-copies.md).
No child delegation, independent user interview/approval, backend build, shipping or scope
expansion. Return questions to the parent; if subagents are unavailable, work inline and
record the limitation. The parent inspects results and reconciles them into one plan/tickets.

## Preview the actual app

For existing apps, edit actual app UI source in the task's isolated worktree during
Discussion/Planning. Use its real route, shell, navigation, surrounding content, styles,
components and assets. A dialog includes its real underlying page/opening action. Do not
reconstruct a simplified shell or isolate a control unless explicitly requested.

Use existing fixture/mock mechanisms or bounded reversible simulation for unfinished
behavior. Keep reviewer notes and simulation controls outside customer UI. State what is
simulated; do not use live data writes, migrations or full backend implementation just to
preview UI. Build carries approved UI code forward and replaces simulations with real behavior.
Native apps use an actual platform/simulator preview. Standalone interactive HTML is limited
to new apps or explicitly requested throwaway exploration; if an existing app cannot start,
investigate/report that blocker instead of passing off a reconstruction as representative.

Start/reuse one suitable task-owned server with project-supported commands and a supported
persistent process mechanism. Record worktree, source/dirty snapshot, command, port, process
ownership and setup in the UI contract. Verify an existing instance serves this task's source
before reuse; do not hijack another task's process or port. Worktrees do not isolate runtimes.
Use local/isolated data and existing permissions, not production mutations or public exposure.

## Craft, character and review

Apply Impeccable's relevant playbooks as working guidance, scaled to the change:

1. Establish product-specific hierarchy, density, composition and brand expression.
2. Build the app-native preview with realistic content; use layout/typeset/adapt for
   mobile and desktop. Use Operate for app/task UI and Read for documentation.
3. Review rendered spacing, alignment, typography, hierarchy, responsive layout and
   control details. Apply clarify: remove repeated meaning, filler, extra headings and
   implementation commentary while retaining essential instructions, labels and disclosures.
4. Review character against the app's identity. When generic, use bolder/delight to improve
   a justified composition or existing brand element. Mascots, illustration and motion
   are contextual choices, not required decoration or permission for unrequested assets.
5. Apply polish/harden and recheck important interactions. Do not expose internal operations
   as messages/retry controls/dialogs unless the agreed experience requires them.

Always check both mobile and desktop before presenting. Use supported sizes, otherwise
390px/1440px plus 320px for overflow. Exercise keyboard/touch, long content and relevant
entry/result/failure paths. Inspect copy case, chevrons, wrapping and overflow; fix and recheck
observed quirks. Missing browser/device observation remains unverified, never a claimed pass.

Use ../../agentation/SKILL.md for selected React app visual feedback. Scope annotations to
this task/session; clipboard is a fallback when a direct connection is unavailable. Annotation
resolution is not whole-design approval. Do not require React tooling for native/non-React apps.

## Approval, handoff and preview lifetime

Give a clickable working entry URL at the relevant starting page, what to try, and material
simulation limits; native work provides the equivalent device/artifact entry. Verify it
serves the stated candidate immediately before handoff. localhost is not automatically
reachable from a phone/remote session; establish review access without unauthorized exposure.

Record exact source/commit plus preserved dirty snapshot, routes/setup, component/SDK mapping,
checked viewport/input states, limits, and the user's approval in the existing UI contract.
A URL alone is not an immutable target. Preserve earlier revisions; identify replacements and
their authority. A material UI departure returns the affected decision for approval.

Discussion uses the preview to settle intent; Planning refines the same implementation and
presents it with the reconciled engineering plan. Keep the app available through agent
acceptance and the final merge-review window, refreshing source identity after rebuilds.
Follow [verification](ui-verification.md) for runtime checks and cleanup. Stop only owned
resources once review/merge or cancellation makes them unnecessary; preserve evidence first.
