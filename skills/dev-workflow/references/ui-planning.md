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
links, actual design-system/component paths, installed SDK identity, brand guidance,
existing illustration/mascot assets and strong adjacent app examples. Include scope,
required states, exclusions, actual host page/route and entry/exit actions, owned
worktree and local HTML output paths. Include the surrounding shell/content needed
to judge the change in place, not just an assignment to draw its control. Inspect
this visual context before designing; shared components provide consistency,
but the composition still needs intentional design.
It loads ../../impeccable/SKILL.md and only the applicable design/SDK references;
the parent need not ingest every design playbook. No child delegation, independent
product interview/approval, production implementation, shipping or scope expansion.
Follow working-copy ownership; if it writes a mockup it is a writer, not a read-only
researcher. Do not edit the same checkout concurrently. If workers are unavailable,
perform the same work inline and record the limitation, not a fictitious handoff.

Use Impeccable's Operate mode for app/task UI, Read for documentation, and other
modes only for the actual requested surface. Preserve product styling over generic
anti-slop preferences. Return the local HTML entry files, checked mobile/desktop
states and interactions, production-component/token/SDK mapping, limitations and
engineering implications. The parent reconciles the findings into the final plan
and tickets before one plan approval.

## Required design passes

Review both craft and character, scaling depth to the change. Use Impeccable's
applicable playbooks as working instructions, not merely names in a checklist:

1. Establish direction from the product's visual context: choose hierarchy,
   density, composition and relevant brand expression for this screen.
2. Create the interactive HTML mockup in the app's component language with
   realistic content. Use layout/typeset/adapt guidance for both presentations.
3. Review craft and comprehension in the browser. Inspect rendered layouts and
   relevant computed styles for spacing relationships, alignment, typography,
   hierarchy, responsive composition and control details. Apply Impeccable's
   clarify guidance to the complete interaction. For each heading, sentence,
   status and interruption, ask what the person would lose if it disappeared.
   Remove repeated meaning, filler and implementation commentary when the action,
   outcome and consequences remain clear. Keep labels, essential instructions,
   accessibility information and necessary disclosures. Use the product's
   vocabulary rather than narrating its machinery.
4. Review character: does this feel specific to this product or interchangeable
   with a generic app? Consider composition, color, copy, interaction and existing
   brand assets. Use the product's visual vocabulary deliberately. If the result
   feels generic or misses an appropriate brand opportunity, load the bolder or
   delight playbook and strengthen an existing brand element or composition choice.
5. Apply polish/harden fixes and recheck appearance and important interactions
   on mobile and desktop. Craft defects or an unexplained generic result require
   another internal pass before delivery; record concrete fixes and limits.

Character is contextual: a dense working screen may express it through precise
typography and layout; onboarding may benefit from an existing mascot. Mascots,
illustration, motion and decoration are choices, not mandatory additions. Preserve
product clarity and the agreed design system; no unrequested assets or redesign.
Keep these decisions and checks in the existing UI contract, not another report.
These internal passes add no phase, toolkit or approval gate; the parent presents
one reconciled plan.

## Interactive HTML mockups

Create mockups as standalone local HTML files under mockups/<task-slug>/.
Use as many linked HTML files as the flow requires. Include local assets and
CSS/JavaScript as needed. They must open directly in the browser without a
development server, preview server, backend, build watcher or network dependency.

Feature mockups must show the proposed change within its actual application
context. Inspect the host page/route, layout and relevant workflow before drawing.
Reproduce the relevant page shell, navigation, surrounding content and realistic
data. Include enough preceding and resulting states to evaluate fit and behavior.
For a dialog, show the page beneath it and the control that opens it; for an inline
change, show its surrounding section and neighboring content. Keep unchanged
surroundings representative; they need not be fully functional. Do not rebuild
unrelated flows. An isolated component demonstration is appropriate only when the
user explicitly requests one. Smallest useful means sufficient context for review.

Model the app's actual components: inspect its shared controls, design-system
tokens, styles and installed SDK behavior, then reproduce their appearance and
relevant interactions in HTML/CSS/JavaScript. Do not invent a different component
style or require framework runtime imports. Record which production components
each mock control represents; the mockup does not prove SDK/runtime correctness.

Make the controls relevant to the design review work: navigation, menus,
dropdowns, dialogs, tabs, selection and representative state changes as applicable.
Use local fixture data and simulated actions. Implement enough interaction to
evaluate the proposed experience, without building the full feature or connecting
to live services. Keep fixture controls and explanations of simulated or out-of-scope
behavior in reviewer notes or a separate test panel, outside customer-facing UI.

Cover mobile and desktop. Use project-supported sizes; otherwise check 390px
and 1440px, plus 320px for overflow. Exercise touch/keyboard behavior and long
content. Exercise the agreed experience and consequential failure paths on both.
Derive visible states from the person's action, expected outcome and necessary
decisions, not from a list of backend statuses. Optional background activity
should not create another interaction unless the product decision explicitly
requires one. Verify internal handling preserves the agreed experience without
inventing progress messages, retry controls or dialogs.

Open the local HTML files in the browser before presenting them. Inspect the
rendered layouts and exercise the important controls. Verify the change is shown
in its real page context and can be reached through its representative entry
interaction; a styled control on an otherwise blank page is not a ready feature
mockup. Check spacing, alignment,
copy case, chevrons, wrapping, overflow and responsive presentation. Fix observed
issues and recheck. Record the files, viewport/input setup, interactions checked
and remaining limitations. If local-file browser access is unavailable, report
that blocker; do not substitute a server.

Deliver clickable links to the HTML entry files and concise instructions for
what the user can interact with. The HTML files are the review deliverable.

Before approval, record the proposed HTML revision in the task's UI contract
under the record rules. Preserve the exact HTML/CSS/JavaScript and required assets.
After approval, retain that revision; identify later revisions and their applicable
approval/authority instead of silently changing the approved target.

Present the mockups with the reconciled engineering plan. Product uncertainty
returns to Discussion; ordinary mockup corrections need no new permission.
Recorded auto follows the same artifact and verification requirements within
existing scope and never replaces human UAT.
