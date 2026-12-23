# pi-config

Portable personal configuration for [Pi](https://github.com/earendil-works/pi-mono).

## Install

Pi and Python 3 must already be available. Clone and run:

```sh
git clone https://github.com/pb-crackers/pi-config.git ~/.config/pi-config
~/.config/pi-config/install.sh
```

The installer:

- backs up conflicting managed paths;
- symlinks the global instructions, settings, theme, and selected skills;
- installs the exact configured Pi package versions;
- verifies the result.

It is safe to rerun. Git does not execute scripts automatically after cloning, so the explicit `install.sh` step is required.

## Update

```sh
git -C ~/.config/pi-config pull --ff-only
~/.config/pi-config/install.sh
```

Run `./verify.sh` at any time to check links, skills, and package versions. It warns when shared `~/.agents/skills` may also be discovered by Pi.

## Included

- `AGENTS.md` and `CHANGELOG.md`
- Pi settings and model preferences
- staged development workflow skills for todo capture, debugging, discussion,
  planning, independent plan/build review, implementation tickets, agent acceptance,
  and permission-gated shipping
- Impeccable-backed UI planning: project design authority, installed UI SDK reuse,
  actual app-source previews on mobile/desktop, inspected before user UI approval;
  Agentation feedback and a tested running preview in the final merge report
- Pinned Impeccable and UI SDK guidance shared with Pi/Codex/shared agents;
  the installer archives superseded frontend-design outside skill discovery
- `unslop` retained for explicit cleanup requests rather than another mandatory pass
- Obsidian-backed feature backlog, separate active/resolved bug tables, canonical
  task reports with concise summaries, a compact implementation-log table, and a
  repository outbox for offline updates
- `supabase` and `supabase-postgres-best-practices` skills
- Omarchy system theme
- Pinned Pi package declarations
- Pi's built-in MCP support (personal servers stay in `~/.pi/agent/mcp.json`)
- Pi-only exclusions for duplicate shared Supabase skills; other tools keep their copies

## Workflow modes

Use `/skill:dev-workflow [task]` in Pi (or `$dev-workflow` in Codex). Phase records
are actionable instructions: confirmed brief → engineered plan → executable tickets
→ observed verification and next action. Relevant data/code design guidance is loaded
by Planning, workers and reviewers; JSONB is restricted to unqueried flexible metadata.

Add `--supervised` for a large migration/investigation when you want one task-specific
read-only Codex supervisor resumed at meaningful checkpoints. It checks progress,
evidence and proposed next steps; it is not an implementer or a replacement for the
independent plan/build reviewers. It cannot approve UI, merging or deployment.
`--auto` separately delegates minor product/plan choices within confirmed scope.
Both flags may be combined without increasing permissions. Normal user Discussion,
plan/UI approval and explicit final merge permission remain unless actually delegated
within the existing rules. A saved session provides continuity; canonical records
remain the durable source of truth.

## Deliberately excluded

Credentials, MCP configuration, sessions, history, caches, trust decisions, generated Herdr integration code, and operating-system-provided skills are not tracked.

The vendored Supabase skills come from [`supabase/agent-skills`](https://github.com/supabase/agent-skills) and retain their MIT license files.

The vendored [Unslop](https://github.com/heydamir/unslop) skill by Damir Sokolovsky retains its CC BY 4.0 attribution, license, and pinned source revision under `skills/unslop/`.

Impeccable and UI SDK guidance retain their upstream instructions, references,
licenses and pinned provenance under their skill directories. Small personal
entrypoints integrate them with the workflow's approval and execution boundaries.
Impeccable's optional engine is version/checksum-pinned by its upstream launcher;
engine caches are not part of this repository. No automatic design hooks or
application dependency changes are installed by this configuration.

Use `python3 scripts/dev-storage.py --help` for storage inventory, free-space
checks and single-worktree cleanup. Cleanup previews by default.
