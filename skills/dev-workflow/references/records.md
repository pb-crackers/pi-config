# Project queues and task reports

Use the configured active vault and canonical project folder from dev-workflow.
These are indexes into task records, not additional copies of their reports.

## Resolve the project and offline writes

Use the active vault configured in dev-workflow, never a backup/former vault.
Derive the lowercase kebab-case slug from the canonical repository directory
(non-alphanumeric runs become hyphens), not a task worktree name. Reuse the one
vault project folder matching that normalized slug; ask if multiple match,
otherwise create it. Reuse its single `*-Features.md`, or create
`<slug>-Features.md` with Feature Ideas, Improvements, Brain Dump and Roadmap.
Keep small categories together; do not rename/split indexes without scope.
Use the queue/task/log layout below. Repository TODO/plan Markdown is legacy
history, not a second writable workflow source.

If the vault is unavailable, append every intended mutation to
`OBSIDIAN_OUTBOX.md` at the active task worktree root: timestamp, vault-relative
target path, operation and complete content. Repository writes require the
owned worktree, even for the outbox. On resume find the recorded worktree/outbox;
when access returns reconcile entries in order before further planning writes.
Preserve conflicting versions and ask when unsafe to merge. Delete the outbox
only after all entries are applied; a half-applied move is not complete.

| File | Purpose |
| --- | --- |
| `<project>-Features.md` | Open feature ideas, improvements, brain dump, roadmap |
| `bugs.md` | Active standalone bugs, one short table row each |
| `Tasks/<task-slug>.md` | Short canonical index: metadata, Current state, authority and artifact links |
| `Tasks/<task-slug>/spec.md` | Discussion product specification and instructions for Planning |
| `Tasks/<task-slug>/plan.md` | Researched engineering instructions and verification plan |
| `Tasks/<task-slug>/tickets/<ticket-id>.md` | Bounded implementation assignment and evidence |
| `bugs-log.md` | Resolved bug rows with task link, resolved date and PR |
| `implementation-log.md` | Compact shipped-feature/improvement table linking to tasks |

## Groups, executable tasks and tickets

Use existing `Tasks/` paths, not a new tracker. A broad request containing
distinct outcomes may keep its original record as a lightweight coordination
group with `Record role: group` (separate from its existing Type). Executable
tasks omit that field or use `Record role: task`. Do not add group records for
ordinary single-task work or bulk-reorganize existing records without scope.

Group records preserve the original request, agreed included/excluded outcomes,
cross-task dependencies, applicable authorization sources and links to executable
tasks. They use `Status: tracking` while agreed tasks remain and `done` only
after all agreed outcomes have accepted, merged completion evidence. They do not
have their own implementation tickets, Build assignment or mandatory worktree.
Record intentional deferrals/cancellations explicitly with user authority; do
not disguise them as delivered outcomes. Group progress is a summary of linked
task evidence, not a second copy of task specs or invented phase transitions.

Each executable task keeps its short index at `Tasks/<task-slug>.md`, with optional
`Group: [[<group-slug>]]`, phase, dependencies, authorization and exact active links.
For new work, Discussion writes `Tasks/<task-slug>/spec.md`; Planning writes
`Tasks/<task-slug>/plan.md`. Create each when that phase does the work, not as empty
placeholders. Keep substantive requirements in those files, not duplicated in the index.
Create/resume the owned
working copy at the start of repository-changing work under dev-workflow, not only
when implementation starts. Group rows link to
the structure; executable tasks have their own matching queue rows. Tickets
live at `Tasks/<task-slug>/tickets/<ticket-id>.md` with no queue row. Their engineering
steps/checklists are not additional tickets unless they deliver distinct outcomes.

Read the group summary and selected task, not every sibling. Do not migrate,
rename, delete or duplicate existing reports merely to adopt this hierarchy.
Existing inline specs/plans and direct-child ticket paths remain valid on resume.
Read their recorded authoritative sections fully; the index is not sufficient input.
Adopt the folder layout for existing work only when deliberately authorized; preserve
content, stable ticket IDs, history and approvals and repair incoming links. Never
reorganize an active task owned by another session just to adopt the new layout.
When deliberately splitting an existing record, preserve its original report,
type, dates and links, link the extracted tasks and put each requirement's
authoritative detail in one task. Preserve existing bug identity and priority;
splitting does not imply resolution or create duplicate bug reports.

Shipping a task completes only that task. Update its group's linked rollup,
leaving siblings untouched. A group is not shipped by association with one PR;
retain its active row until all agreed work is accounted for, then record the
aggregate completion and links without duplicating delivery log rows.

## Read progressively

Choose the queue for the work requested. Search an implementation/bug log by
title, date, PR or domain terms when past work is relevant; do not read whole
archives as routine preflight. A log row is a pointer, not a specification or
proof that every follow-up is complete.

Open the selected task's metadata, `Current state` (or legacy summary), and headings
first. Follow the active spec/plan links (or existing inline sections), then read the
sections needed: current scope, complete active plan and
criteria, applicable decisions/approvals, dependencies, validation or relevant
prior attempts. Follow child/evidence links only when needed. Read more whenever
an answer depends on it; context economy must not omit an active requirement,
constraint or approval boundary. Do not routinely ingest all historical sections,
all child tasks, raw logs, screenshots or archive contents.

## One current specification

The task index links one authoritative product spec and engineering plan. New
Discussion/Planning outputs live in `spec.md` and `plan.md` inside the task folder;
existing recorded layouts remain valid. A single authority does not mean a single
physical file or a compressed index replacing the full requirements. Reconcile
changes in the authoritative artifact, without copied competing specs/plans.
Discussion's confirmed brief instructs Planning: outcome/experience, boundaries,
invariants and operating expectations, known evidence, questions to investigate,
decision criteria and required outputs/stopping point. Distinguish confirmed choices,
hypotheses and delegated discretion; do not preselect uninvestigated architecture.
Planning instructs Build with the researched approach, actual contracts/code anchors,
order/dependencies, verification and relevant operating/migration obligations. Tickets
are direct bounded instructions plus precise canonical links, not copied plans.
Completion records actual changes/evidence/limits and the next justified action;
reported recommendations do not create authority. A fresh next-phase agent must be
able to act without reconstructing the parent's chat. Scale detail to consequence,
not a fixed document length; link substantive investigation detail when needed.

Make the active product decisions, engineering plan, criteria and applicable authority
identifiable from Current state. Keep consequential open questions/assumptions explicit;
do not present an agent interpretation as user agreement. Link detailed contracts and
artifacts once rather than copying competing versions into each ticket.

When a decision changes, update its authoritative active section and reconcile affected
mockups/UI contract, tickets, subagent assignments and checks before execution resumes.
Preserve the previous decision and approval/evidence as superseded history, identifying
what replaced it; historical approval does not approve a changed target. Keep unaffected
decisions intact. Build and QA use the reconciled active spec, not stale chat or whatever
was implemented. Resume entries point to that spec rather than restating it.

## Approved UI records

For new UI work, keep the UI contract at `Tasks/<task-slug>/ui.md`, linked from
the task index, spec and plan where applicable. Existing inline UI contracts remain
valid; preserve their recorded authority. Create no UI file for non-UI work or
duplicate project design system. Record actual UI approval separately from
plan approval, agent acceptance and merge permission. Include:

- Approved app-source revision plus preserved dirty snapshot/assets, approval
  source and scope. A running URL alone is not an immutable approved target.
- Actual host route, shell/content, entry/result interactions, component/wrapper
  paths, SDK version/props, tokens and responsive/focus/save/cancel rules.
- Mobile/desktop viewport/input setups, observed interactions and limits; agreed
  hierarchy, spacing/density, composition and deliberate brand/character choices.
- Agreed user actions/outcomes and necessary visible copy/states; link internal
  recovery/detection contracts rather than turning them into product copy.
- Simulation/fixture limits and what Build must replace. Preserve the actual app
  implementation through Build; standalone HTML is only a scoped fallback under
  [UI planning](ui-planning.md), not a substitute for an unavailable existing app.
- Review entry URL or native equivalent, setup without secrets and owned process/
  device/port/command/worktree. Verify the served candidate and keep a supported
  persistent preview available through the review window. Record failures honestly;
  do not claim a stopped process is running or expose it publicly without authority.

Preserve approved source snapshots when iterating and record what supersedes them
under applicable authority. Material UI changes need user approval; resolving
Agentation notes is not whole-design approval. Tickets/subagents load precise
assigned sections and real app/source context, not unrelated screens or archives.

## Independent review records

Keep plan-review and implementation-review evidence in existing task/ticket
sections, with links to any detailed artifacts; no separate review report is
mandatory. Record reviewer/run identity and assignment, authoritative spec/ticket/
UI sections and candidate/base/dirty-snapshot identity, concrete findings with
evidence/impact, parent disposition and correction/check/follow-up results.
Superseded evidence stays historical. Material plan/code changes invalidate the
affected review; a successful reviewer response alone proves neither runtime
acceptance nor UI/merge permission. Missing review stays unmet, not fabricated.

## Optional supervision records

For explicit --supervised, record enable/disable source and task identity, exact
session/journal pointer, current checkpoint/candidate, outstanding findings and next
action in Current state. Details live under Tasks/<task-slug>/supervision/ using the
[supervision contract](supervision.md). Keep its state/session separate from auto-review
and independent implementation reviewers. The parent records directive/disposition
and verifies changed artifacts and authority before continuation. Journals preserve
prompt/events/responses and evidence identity; they are not another active spec or
permission source. Do not erase findings when disabled, copy another task's session,
or treat a stale response as current. No always-running/background-progress claim.

## Database and release records

For database-changing tasks, follow [database release](database-release.md).
Keep stable `## Database rollout` and `## Verification evidence` sections in
the engineering plan for new work, linked from the index; existing task sections
remain authoritative at their recorded paths for design, authorization and results.
Record exact ordered files/content identity and source revision, target/owner,
`Database change: none / standard / scheduled`, compatibility/release order,
tests, recovery/stop limits, approval scope and remaining action. Track each
environment as `not-needed`, `pending`, `blocked`, `applied-unverified` or
`verified`, with time/evidence; unknown history is a blocker to the affected
operation, not an invented applied/unapplied result. Applied is not verified.
After partial application, retain `applied-unverified` and committed-file facts
while recording the blocked next action separately; do not hide applied SQL.

Use one project `release-status.md` as a current index, not a release archive:

| Environment | Last verified source/artifact | Database state | Observed at / evidence |
| --- | --- | --- | --- |
| Staging | Exact IDs or unknown | Migration set/latest ID plus verification limits | Timestamp and task heading link |
| Production | Exact IDs or unknown | Migration set/latest ID plus verification limits | Timestamp and task heading link |

| Rollout/task | Environment | Pending action | Approval/blocker | Owner |
| --- | --- | --- | --- | --- |
| Task heading link | Target | One concise action | Actual boundary | Assigned operator or unassigned |

Keep only current environment rows and open actions, one row per rollout rather
than migration file. No SQL, raw checks, completed history or copied plans. Use
project-qualified Obsidian links to stable headings, e.g.
`[[wholesale-photo-app/Tasks/example#Database rollout]]`; escape alias pipes in
tables. Preserve enough plain text to identify state/action. When changing a
heading, repair incoming links. Details/history remain in linked tasks; actual
migration files and environment history/schema remain authoritative.

The coordinator refreshes matching rows after verified releases/applications,
new pending work and known invalidation; remove resolved/cancelled action rows
only with evidence/explicit authority retained in the task. Distinguish observed
at from index-edited time; keep unknown/stale state explicit. Planning reads the
small index, then only relevant linked details; do not query all environments
every session. Create it for projects with release environments when needed,
not every capture or database-free task. Use the existing outbox when offline.

Required rollout work prevents overall task completion after merge: keep
`shipping`, the active queue row and Current state owner/blocker/next action
until delivered or explicitly deferred into a linked owned follow-up. Code-merge
evidence remains recorded; do not erase it or call a pending release complete.

## Current state and resume

Keep one short `## Current state` near the top of an executable task. Replace
an existing `Record summary` rather than maintaining parallel summaries. Include:

- Agreed goal and scope boundaries, with links to the current brief/criteria.
- Current phase and active ticket if any, plus recorded authority source/limits or the
  confirmation still awaited. Status or this summary alone cannot grant approval.
- Precise links/sections for applicable decisions, plan, tickets and evidence.
- Completed versus remaining work, including which checks were actually verified.
- Worktree/branch when assigned and last verified revision or dirty-state evidence;
  keep full ownership/environment details in their existing section.
- The next concrete action and any blocker or reason for waiting.

Before starting or resuming phase work, the coordinator verifies actual state
and authority, then records the task's current workflow `Status`, active ticket
(or none) and concrete next action in `Current state`. On every transition,
including returns to Discussion, Planning or Debug, update these and the matching
queue row before continuing work. Keep task phase distinct from ticket status
and UAT session state; a subagent cannot advance the parent phase.

Also refresh before handoff or an unavoidable pause, and when decisions or
verified state materially change. Keep details/history once in their canonical
sections/files; this is a navigation and continuation entry point, not a second
specification. Completed tasks retain completion PR/date and unresolved
follow-up/cleanup pointers here.

On resume, read this entry plus all referenced active scope, requirements,
decisions and authority needed for the next action. Verify actual Git/worktree
state and relevant artifacts before writing or trusting prior completion; a
stale summary cannot override newer evidence or a user pause/revocation. Resolve
discrepancies safely and update the entry, asking only when user input is needed.
For older tasks without it, reconstruct from existing records and evidence when
that task is next used; do not bulk-rewrite the vault or invent missing approvals.

Checkpoint internally without ending actionable Build or emitting a progress
message. This adds no phase/session reset, approval gate or automatic advancement.
Keep history below the entry, marking superseded material clearly; preserve task
paths and existing links.

## Active bug queue

```markdown
# Bugs

| Priority | Bug | Summary | Status | Reported |
| --- | --- | --- | --- | --- |
| P3 | Contact card overflow | Several linked properties expand the card | reported | 2026-11-18 |
```

Keep the summary to one meaningful sentence even after the title becomes a
task link. Never replace all explanatory text with a bare link. Use a task link
such as `[[Tasks/contact-card-property-overflow]]`; inside tables escape the
alias separator if using an alias (`\|`). Escape pipes and flatten newlines in
cells so pasted reports cannot corrupt table columns. Screenshots, long reports,
logs and implementation details belong in the task, not the queue.

Preserve user-assigned priority. Use `Untriaged` when none was supplied; do not
silently choose a P level or reprioritize. P0–P3 are scheduling priorities;
they are separate from workflow status. Recommend changes with impact evidence
and let the user decide. Use `YYYY-MM-DD` dates, preserving the original reported
date through edits, investigation and reopening. Do not invent a missing date.

## Capture and expansion

For a new bug, capture a plain-title row with `Status: reported`; a task file is
not required yet. If a long report cannot fit without losing details, preserve
it in a linked report-only task with `Status: reported` at capture time. Do not
create empty report files for one-line intake. Search for the same title/symptom or known task link before
adding a duplicate. Read only matching archived entries when checking whether
an issue is a reopen; do not load every completed report.

When the user selects the bug for investigation, create or reuse its one
`Tasks/<task-slug>.md` and replace the row's title with a link. Preserve the
original report verbatim in that task before shortening an existing description
in the queue. Record:

```markdown
# Bug title
Type: bug
Status: debugging
Priority: P3
Reported: 2026-11-18

## Original report
<the full original description, preserved>

## Expected behaviour
## Actual behaviour
## Reproduction
## History
```

Missing expected behaviour or reproduction stays unknown until established.
Debug adds its diagnosis and evidence to this same record, not a second report.
During an explicitly requested migration, a linked record may use `reported`
until investigation actually starts; reorganizing notes does not begin a fix.

After a task exists it owns the full report, current priority/status and dates;
the queue is its synchronized overview. Apply an explicit user edit in either
place to the task and matching row. If both copies conflict and intent is
unclear, preserve both and ask instead of choosing silently. On every phase
transition update the row to the task's recorded status. Before expansion, the
queue row itself is authoritative. Feature/improvement tasks stay in their
feature index even when a QA failure sends them through debugging. Child
implementation/decision tickets belong to the parent and have no queue row.

## Resolution and reopening

Create `bugs-log.md` with this table when first needed (or requested explicitly):

```markdown
# Resolved bugs

| Priority | Bug | Summary | Reported | Resolved | PR |
| --- | --- | --- | --- | --- | --- |
```

Only after required agent acceptance, explicitly authorized confirmed merge and
any required rollout,
move a standalone bug's row from `bugs.md` into this log. Retain its priority, summary, reported date and
canonical task link; add the actual resolved date and PR when available. Set
the task to `done`, record `Resolved: YYYY-MM-DD` and the PR/completion evidence,
and synchronize the log from those values. Passing tests or awaiting UAT is
not resolution. An explicit dismissal/duplicate decision must be labelled as
such in task history; do not present an unimplemented dismissal as a shipped fix.

For an explicit reopen, preserve the previous resolved date, PR and evidence in
task history before moving its row back to `bugs.md`. Reuse the task and original
reported date; record the new report/reopen date and clear the current resolved
field. A reopened report starts as `reported` until investigation is requested.
Do not leave a duplicate current row in both queues or erase past resolution.

Features/improvements move from the feature index to `implementation-log.md`
after merge and any required rollout. Never create a bug row merely because a
feature failed validation.

## Implementation log

Use one short row per shipped delivery, linking related parent tasks in the same
row when they shipped together. Do not duplicate rows for every child ticket.

```markdown
# Implementation log

| Completed | Work | Outcome | PR |
| --- | --- | --- | --- |
| 2026-11-18 | [[Tasks/photo-pipeline]] | Integrated durable photo processing | PR link |
```

`Completed` is the recorded completion date, `Work` links to canonical task
records, `Outcome` is one concise user-facing sentence, and `PR` links to the
merged change when available. Escape table pipes and keep cells on one line.
Do not invent a completion date/PR or claim unshipped work as complete.

Before writing or shortening a row, preserve full completion details in linked
task-folder artifacts; the index keeps the concise result and pointers. Preserve
acceptance, exact candidate/merge commits, checks/evidence, deployment
boundaries, limitations, cleanup and follow-ups. Keep the task `done` after
completed shipping and update its current-state entry; pending cleanup or a
subsequent action remains explicitly visible. Keep actionable follow-up pointers in the active
feature index when needed without reopening already shipped implementation.
Later cleanup updates belong in the task, not new paragraphs in the log.

When converting prose, first preserve every original detail in an appropriate
linked task and verify it before replacing the log. For a multi-task delivery,
put shared completion detail in the integration parent and link it from related
tasks rather than duplicating the narrative. Retain existing recorded dates,
PRs, statuses and task paths, and check known incoming section links before
removing old log headings. Do not rewrite unrelated history or create annual
archives until their size or a requested workflow actually warrants it.

## Candidate-specific UAT records

Keep `Tasks/<task-slug>/uat.md` for resumable agent acceptance, linked from the
canonical task. Planning defines stable case IDs, requirement links, setup/actions
and expected outcomes; Build prepares the candidate and evidence. The agent runs
the actual browser/device/service scenarios and persists observations under
`uat-feature`. The former [GSD UAT](https://github.com/pb-crackers/gsd-nitty-gritty/blob/979843c0befc1de28a124a358abb8ad4de4cd4b6/templates/UAT.md)
pattern supplies durable history, not a requirement for manual user testing or
implicit document commits.

A compact record contains:
- Session state: `testing`, `review`, `awaiting-retest` or `accepted`; active/next
  case, dates, source/dirty snapshot, integrated target, artifact and environment.
- Case index: stable ID, criterion/feature, expected-result summary, latest result
  and tested candidate. Setup/steps live once under each case.
- Results: `pending`, `passed`, `failed`, `blocked`, `skipped`, `not-run`; actual observations,
  evidence, commands/tool interactions and limitations. Test assertions or mocks
  alone are not evidence of the actual app's end-to-end behavior.
- Repair history: failed attempts, diagnosis, linked tickets/RCA, corrections,
  before/after behavior, why it changed and affected retest/review results.
- Product decisions: explicit user-approved scope/UI changes or waivers, with
  criteria/authority identified. Never silently drop a required failing case.

Resume against the recorded candidate. On rebuild reset failed/affected cases and
retain unaffected results only with [integration applicability](integration.md)
evidence. Preserve prior failures and real historical human results; never relabel
old approvals as agent observations or overwrite quoted user bug reports.
Session `accepted` means required cases passed under the current agreed scope;
blocked/skipped/not-run/pending/failed never silently count as passing. It grants no UI
approval or merge permission. Keep task `awaiting-uat` during acceptance; technical
repair routing records the actual Build/Debug/Planning phase. No default request
for the user to test or approve each case.

## Merge-review handoff and authority

Record UI approval, plan approval/delegated execution, agent acceptance and explicit
merge permission separately with source/scope and candidate identity. Plan approval
covers in-scope implementation, acceptance and commit/push/PR/check preparation;
it does not authorize merge or deployment. Legacy `approved-to-ship`, completed
tickets, --auto and annotation resolution cannot grant missing merge permission.

After acceptance, Shipping prepares the PR/gates/risk assessment and presents:

| Test | Outcome | Notes |
| --- | --- | --- |
| Actual scenario | Passed / Failed / Blocked / Not run | Observations, repairs, evidence/limits |

Include PR link and merge request, tested local app entry URL at the relevant page
(or actual native/non-UI equivalent), setup without secrets, candidate identity,
review outcome, material functionality adjustments and limits/risk. Keep preview,
report and PR aligned and preserve the review target until no longer needed.
Set `awaiting-merge` with the exact wait: user permission, required check or blocker.
Do not call a failing/blocked candidate merge-ready or enable auto-merge while
permission is pending. The final user package replaces routine Build/QA updates.

Record permission and its applicable candidate/scope before merge. Routine verified
behavior-preserving refreshes may retain it within scope; material changes require
an updated package and applicable permission. After merge, record real merged SHA,
post-merge check/release outcomes, owned-resource/worktree cleanup and verified
local-main/remote-main equality or a preserved sync blocker. Passing acceptance or
merge alone does not complete required Shipping follow-through. Do not bulk-migrate
historical tasks or infer missing historical authority.

## Scoped migration and offline work

For a requested project migration, preserve all original reports, priorities,
dates, task paths and unrelated feature sections. Move active bugs into
`bugs.md`, resolved ones with evidence into `bugs-log.md`, and preserve detailed
descriptions in existing or report-only task records before shortening rows.
Leave a short Bugs link in the existing feature file so users and old links can
find the queue; never leave duplicate authoritative bug tables. Do not infer
resolution from a blank/missing field or split other feature categories by
default. Re-read before writing so concurrent note changes are not overwritten.

When offline, queue every intended row, task, log and index-link mutation in the
task worktree's `OBSIDIAN_OUTBOX.md`, with timestamp, target path, operation and
complete intended content. Do not treat one applied half as a completed move;
reconcile all parts under dev-workflow's conflict-preservation rules.
