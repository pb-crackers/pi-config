# UI exploration and planning

Load for UI/interaction work. Discussion may use exploratory HTML to resolve product
choices; Planning refines that direction with engineering into one approved plan.
Use the current spec and existing mockups. Engineering defines contracts, data flow
and recovery; UI defines the agreed customer experience. Neither independently
invents product behavior. Reopen consequential grey areas through Discussion.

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

## Bounded design subagent

Delegate one coherent surface or flow to a fresh design subagent with a bounded
assignment. In Discussion, give it the specific experience question and known
constraints; in Planning, include the researched engineering contracts. Supply:

- Current spec/decisions, existing HTML and actual host page/route with representative
  shell/content and entry/result interactions.
- Agreed customer-visible actions/states, internal-only handling and exclusions;
  engineering conditions are context, not a requirement to display each one.
- Actual design-system/component paths, installed SDK/version, brand guidance,
  existing illustration/mascot assets and strong adjacent app examples.
- Owned worktree, output paths and checks. A mockup writer needs exclusive ownership
  under working-copy rules; never edit its checkout concurrently.

The subagent loads ../../impeccable/SKILL.md and applicable design/SDK references,
so the parent need not ingest every playbook. Use Operate for app/task UI, Read
for documentation and other modes only for the requested surface. Product styling
remains authoritative. No child delegation, independent product approval/interview,
production implementation, shipping or scope expansion. Return product questions
to the parent. If subagents are unavailable, work inline and record the limitation.

Return local HTML entries, checked mobile/desktop interactions, production-component/
token/SDK mapping, limits and engineering implications. The parent inspects results,
resolves conflicts and incorporates them into the current spec and tickets. Discussion
exploration is not final plan approval; Planning presents one reconciled plan.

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

Inspect the actual host page and flow before drawing. Show representative shell,
navigation, neighboring content and realistic data, with enough entry/result context
to judge the change. A dialog needs its underlying page and opening control; an inline
change needs its surrounding section. Unchanged surroundings need not all work.
Do not rebuild unrelated flows; isolate a component only when explicitly requested.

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

Before presenting, open the local HTML and exercise important controls from their
representative entry point in actual page context. Check spacing, alignment, copy
case, chevrons, wrapping, overflow and responsive presentation. Fix and recheck
observed defects. Record files, viewport/input setup, checked interactions and limits.
If local-file browser access is unavailable, report the blocker; do not substitute
a server or claim the visual review passed.

Deliver clickable links to the HTML entry files and concise instructions for
what the user can interact with. The HTML files are the review deliverable.

Before approval, record the proposed HTML revision in the task's UI contract
under the record rules. Preserve the exact HTML/CSS/JavaScript and required assets.
After approval, retain that revision; identify later revisions and their applicable
approval/authority instead of silently changing the approved target.

In Discussion, use the mockup to resolve the experience question. In Planning,
reuse/refine it and present it with the reconciled engineering plan. Ordinary mockup
corrections need no new permission; product uncertainty returns to conversation.
Reconcile changed UI decisions with the spec, tickets and checks; preserve the
applicable approval/authority. Recorded auto uses the same artifacts and verification
within scope and never replaces human UAT.
