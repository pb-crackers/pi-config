# Development storage

Before dependency installs, browser downloads, builds, database rehearsals or
parallel writers, check free space on the volume holding their outputs. Use
pi-config's scripts/dev-storage.py check PATH --min-gib N when available. Set N
from peak simultaneous temporary usage plus headroom. Under pressure, reuse an
existing environment or run fewer writers at once.

- Use the project's pinned package manager and frozen lockfile. Keep pnpm's
  content store on the same filesystem and its automatic import method so it
  can clone or link compatible files. Keep each worktree's node_modules and
  generated state separate. Reuse the default per-user Playwright cache or the
  project's designated shared browser path, with versions resolved by Playwright.
- Register absolute output paths and disposable Docker/Compose resource IDs
  under the task. Use a unique Compose project or task labels. On exit, remove
  task-owned temporary containers, networks and explicitly disposable volumes.
  Preserve persistent/external volumes and shared images. Use scoped teardown
  and existing test traps. Keep global image/build-cache pruning manual until
  usage and rebuild cost are measured. Never reset Colima as routine cleanup.
- Preserve selected failure traces, verification receipts and unique assets
  outside the worktree. Keep success evidence concise. Stop recording video
  or retaining entire successful test runs when the project has no use for them.
  Keep backups, release artifacts and required recovery evidence under their
  existing retention policy. Archive unique files or patches, leaving out
  node_modules, caches and reproducible builds.
- Close each owned task after shipping and before syncing main. Record what was
  removed or why it remains. Use scripts/dev-storage.py audit PATH... --repo REPO
  for inventory and close --help for single-worktree dry runs. Check the exact
  target and preserved patch for squash/rebase. Use --apply only for this task's
  released worktree. Remove explicitly identified disposable ignored files
  separately after inventory. Unknown ownership, dirty state or inconclusive
  preservation leaves the worktree in place.

## Docker and Colima closeout

Record the Docker context, exact Compose project or resource IDs, and whether
each volume is disposable before starting. Use an exit trap or equivalent
teardown for one-shot tests, including failures. Save required logs/traces before
teardown. Use `--rm` for disposable one-shot containers where evidence is captured
outside them. Use the same project/context for teardown as for setup.

Stop and remove only task-owned containers, then remove their unused networks
and explicitly disposable volumes. For Compose, use the recorded project with
`down`; only remove volumes separately when ownership and disposability are
verified. Check the task labels or recorded IDs afterward. Keep a preview or
shared service until its owner releases it, and record any pending cleanup.

During disk maintenance, inspect `docker system df` for the selected context.
Prefer age-filtered unused build-cache cleanup to broad pruning. Preserve tagged
images used for reproducible tests or releases and investigate ambiguous objects
individually. After material Docker cleanup on Colima, trim the verified Docker
filesystem in the affected VM if discard is supported. Compare host free space
before and after. Guest trim totals are not a host savings measurement.
