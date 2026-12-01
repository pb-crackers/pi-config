# UI planning within Planning

Load for any UI/interaction impact. Engineering defines functionality, contracts,
data flow and constraints; UI planning designs how that works on screen. They
inform each other and produce one reconciled plan, not design painted on later.

## Establish the design authority

Find the canonical design entry point, tokens, shared components, real adjacent
screens and component gallery. Use design.md/DESIGN.md OR a documented equivalent
such as docs/design-system/; a missing filename is not permission to redesign or
create a duplicate system. For a genuinely new system, establish a small agreed
foundation before screen design. Extract existing conventions from an incumbent
app instead of replacing its identity. A short index can link existing authority.

Record the relevant type roles, spacing/density, palette/semantic tokens, control
and icon conventions, responsive patterns and copy-case policy. Default English
UI headings/buttons/menu actions to Title Case unless an explicit project policy
says otherwise; prose, user content and localized text retain their conventions.
Write intended strings, not CSS text-transform shortcuts. Design-system changes
are explicit plan decisions. Keep shared rules canonical; link task-specific choices.

## Plan with UI SDK, not around it

For web UI, use UI SDK as the default primitive foundation and existing app-styled
wrappers as the first choice. Check package.json/lockfile and installed version,
load ../../ui-sdk/SKILL.md, read node_modules/@ui-sdk/<framework>/docs/llms.txt,
then the selected components, styling and popup docs. Use matching-version docs,
not guessed APIs or latest examples. When a newer release may materially improve
the planned interaction or avoid custom code, review current release notes/docs
and mention an optional upgrade with benefit, compatibility/migration cost and
validation scope. Do not make being latest a prerequisite or silently upgrade;
use a viable installed-version approach unless the approved plan includes it.
For a new dependency, specify it in the plan;
Planning does not silently install or migrate an app. A different established
foundation or unsupported platform needs an explicit compatibility decision,
not a forced dependency rewrite. Native UI uses its platform components.

Name the actual wrappers/primitives for each planned control, the relevant props,
states and tokens. Where the supported API fits, plan responsive popup/sheet
behavior such as presentation="auto"; style both presentations and validate the
actual touch/viewport behavior rather than assuming narrow width implies touch.
Check SDK defaults before adding icons or CSS: default styles can draw chevrons
and set control heights. One control owns its arrow and layout. Document a real
capability gap and simplest justified alternative before hand-building behavior.

## Bounded design worker

After engineering constraints are understood, delegate one coherent UI surface or
flow to a fresh worker when supported. Give it canonical task/brief/engineering
links, actual design-system/component paths, installed SDK identity, relevant
screens, scope/exclusions, required states and owned scratch worktree/runtime.
It loads ../../impeccable/SKILL.md and only the applicable design/SDK references;
the parent need not ingest every design playbook. No child delegation, independent
product interview/approval, production implementation, shipping or scope expansion.
Follow working-copy ownership; if it writes a mockup it is a writer, not a read-only
researcher. Do not edit the same checkout concurrently. If workers are unavailable,
perform the same work inline and record the limitation, not a fictitious handoff.

Use Impeccable's Operate mode for app/task UI, Read for documentation, and other
modes only for the actual requested surface. Preserve product styling over generic
anti-slop preferences. Return the mockup URLs/files, inspected mobile/desktop
captures, states, component/token/prop mapping, checks, gaps and engineering
implications. The parent reviews the evidence, resolves cross-workstream impacts
and incorporates them in the final design/tickets before one plan approval.

## Required design passes

Use this sequence for UI work, scaling depth to the change: establish context and
SDK/component choices; design both layouts using applicable layout/typeset/adapt
guidance; critique the rendered result; apply polish/harden fixes and render again.
Load the relevant Impeccable playbooks for these passes, not every command or a
full audit for a small change. These are internal quality checks before the
parent presents one reconciled plan, not additional approval ceremonies.

## Render, inspect, repair, present

Always design and browser-render mobile and desktop presentations, not just one
canvas with a sentence about adaptation. Use project-supported sizes; otherwise
start at 390px and 1440px and stress 320px, long content and relevant state variants.
Platform-limited requests must resolve target coverage in Discussion explicitly,
not silently omit a presentation or invent a new desktop product.

Prefer a scratch route/page importing real app controls, fonts, styles and tokens
with isolated realistic fixtures. Do not query live product data or alter backend
behavior for a mockup. Save stable review artifacts under mockups/<task-slug>/ and
link their runtime entry when framework imports require a server; standalone HTML
is acceptable only with explicit fidelity/component-reuse limits. Never approve a
fake dropdown as proof of the actual shared control's behavior.

Open both layouts in a browser. Inspect actual screenshots, not source alone;
exercise relevant menu/select, focus, open/closed and mobile sheet states. Check
spacing/alignment, exact copy/capitalization, one correctly placed chevron,
overflow/wrapping, hierarchy, touch targets and loading/empty/error/disabled states
that apply. Fix observed mockup quirks and inspect again before user presentation.
Retain artifact/revision, viewport/input setup, screenshots and observed results.
If tools/runtime are missing, diagnose or use a supported browser alternative;
report the precise blocker rather than presenting uninspected mockups as ready.

Before approval, record the proposed target in the task's `## UI contract` under
[record rules](records.md#approved-ui-records). Preserve the exact source snapshot,
inspected captures and setup; a mutable preview URL alone is insufficient. Link
each ticket to its screens/states and implementation mapping. Once approved,
freeze that revision; subsequent iterations retain it and identify the replacement
revision and applicable approval/authority rather than silently moving the target.

The parent presents the corrected designs with the engineering plan and concise
component/reuse decisions. Product uncertainty returns to Discussion; ordinary
mockup corrections need no new permission. Recorded auto covers this same design
work within existing scope, never waives browser verification or human UAT.
