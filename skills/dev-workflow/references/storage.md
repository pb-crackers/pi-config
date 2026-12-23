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
