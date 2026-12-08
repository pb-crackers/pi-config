# Database changes and release

Load for schema/data migrations and database-dependent releases, not ordinary
work. Follow project/database-platform instructions and [record rules](records.md).
Keep technical procedures in the existing database/release docs; create a lean
`docs/database.md` map only for projects with a database when needed. It names
environments/owners, tooling/migration paths, history-inspection/testing commands,
release order and recovery links, not a second migration ledger or secret store.

## Authority and Planning

Approved Planning/Build includes isolated implementation, diagnosis and agent
acceptance testing, not merge permission. Explicit user merge approval is separate.
Unmerged
SQL stays on disposable local databases or isolated previews, never shared
staging/production. Merge permission does not grant shared database writes,
release/deploy-guard changes, destructive recovery or deployment. Honor existing
bounded authorization without asking again; project-specific separate approvals
still apply. Read-only checks use existing access/authority; missing access blocks
the dependent operation, not all planning or unrelated implementation.

Inspect the lean release index and relevant linked details. Identify actual
engines/environments/owners, base revision, ordered migrations and supported
starting states, schemas/contracts, permissions and old/new app compatibility.
Plan expand → transition/backfill → contract where needed; code rollback cannot
undo SQL. Account for automatic deployment on merge: require compatible ordering
or an enforced project guard before merging. Explain remaining post-merge work
in plan approval, then carry it in the task's Database rollout and release index.

Classify `Database change: none / standard / scheduled`. Standard requires
justified short, backward-compatible operation suitable for staffed normal hours.
Assess actual table size, lock strength/wait, scans/rewrites, data/backfill volume,
jobs and concurrent app versions. Unknown impact is not evidence for standard;
resolve it before execution. Blocking, substantial or coordinated changes need
an approved staffed low-traffic window, including background jobs, not unattended
night work. Reassess classification on the merged candidate/actual target size.

## Migration history and testing

Before editing an existing migration, inspect history in every affected shared
environment. Treat applied files as immutable; if application status cannot be
established, do not edit that file. Recover missing applied originals and verify
against recorded SQL where available and actual schema/permissions. Never delete,
reset or mark history merely to unblock release. If authoritative history itself
needs correction, make that an evidence-backed separately authorized recovery.
Plan forward correction for every supported starting state; a later file cannot
rescue an earlier file that fails before it runs. Preserve legacy allowed values.

Use project tooling and bounded disposable resources to verify both clean install
and upgrade from representative populated baselines, with synthetic rows covering
all affected record types. Check row preservation, new writes, permissions/RLS,
constraints, applicable concurrency and old/new app compatibility. Demonstrate
important failure diagnostics where useful; do not change assertions to hide
unintended rejection/data loss. Re-run both paths on the integrated candidate
when the base or migration set changes. Local tests do not verify hosted state.

## Preflight and execution

Pin the tested merged source and exact ordered files/content identity. Independently
confirm the target against the resource inventory and running app bindings, not a
folder label. Compare actual history AND relevant definitions/permissions with
reviewed Git; history alone is not a content checksum. Use supported read-only
inspection/dry-run (verify tool semantics). Stop on drift, unexpected files/target,
unknown compatibility or recovery; never update a deploy guard to hide failure.
If reviewed files, target or relevant history/schema change, refresh preflight and
review; existing permission must still cover the actual target/content/action.

Before application, rehearse the exact release sequence on representative disposable
data and staging before production. Confirm backup/recovery point, recovery owner
and isolated restore evidence proportional to risk; account for external files or
services not covered by a DB backup. Record operator, stop criteria for lock waits,
transaction duration and app errors; explicitly bound the actual migration session
(e.g. PostgreSQL lock_timeout/statement_timeout) and verify limits take effect.
Do not assume a quiet window or CLI defaults bound SQL. Serialize shared rollout
with a recorded operator claim and the project's lock/concurrency mechanism;
if target changed under another operator, stop and recheck rather than race.

Apply only the authorized reviewed files in order. Watch locks/errors/app health;
stop when limits are hit. On failure preserve diagnostics and inspect actual
history/schema before retry: earlier files may have committed. Do not blindly
rerun, drop data or assume app rollback reverses SQL. Use reviewed forward-fix or
restore recovery only within its authorization. Keep the old app if compatible.

After apply, first record applied-unverified. Recheck history and expected pending
set, schema/constraints, effective permissions, preserved data and representative
smoke/app compatibility; record timings/files/results before verified. Update the
release index. Handle project guard updates/app deploy/feature activation only
within their own authority; verify live artifact/source separately. Repeat target,
history, backup and authorization checks for production, not staging's evidence.

## PostgreSQL constraint changes

Check the actual engine version. On busy tables, consider replacing the old
CHECK with an expanded CHECK NOT VALID in a short transaction, committing before separate
VALIDATE CONSTRAINT. New writes are checked immediately; existing rows await
validation. The initial change still needs a brief exclusive lock; validation
scans and uses a lighter lock, not zero impact. Validate before dependent writes
are enabled. This is a researched option, not permission to rewrite an applied
migration or a universal migration template.

## Completion and communication

At handoff explicitly distinguish code merged, each environment's applied/verified
SQL, app deployment and remaining approval/action. Required work stays shipping
and indexed with owner/blocker/next action, unless explicitly deferred to a linked
owned follow-up. No blanket done/production-ready claim from merge or SQL exit zero.

Sources: [Supabase migrations](https://supabase.com/docs/guides/deployment/database-migrations),
[backup/recovery](https://supabase.com/docs/guides/platform/backups),
[PostgreSQL 17 ALTER TABLE](https://www.postgresql.org/docs/17/sql-altertable.html).
Use current version-specific documentation for other engines/versions.
