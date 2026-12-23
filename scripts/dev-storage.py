#!/usr/bin/env python3
"""Inventory development storage or close one explicitly owned worktree."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def worktrees(repo):
    records = git(repo, "worktree", "list", "--porcelain", "-z").split(b"\0\0")
    return [
        dict(os.fsdecode(field).partition(" ")[::2] for field in row.split(b"\0") if field)
        for row in records if row.strip(b"\0")
    ]


def patch_id(repo, *args):
    diff = git(repo, "diff", "--binary", "--no-renames", *args)
    return subprocess.check_output(["git", "patch-id", "--stable"], input=diff).split()[:1]


def close(args):
    root = args.repo.resolve()
    path = args.worktree.resolve()
    rows = worktrees(root)
    row = next((r for r in rows[1:] if Path(r["worktree"]).resolve() == path), {})
    branch = "refs/heads/" + args.branch
    if row.get("branch") != branch or row.keys() & {"locked", "prunable"}:
        raise ValueError("Expected an unlocked linked worktree on the recorded task branch")
    if Path.cwd().resolve().is_relative_to(path):
        raise ValueError("Leave the task worktree before cleanup")
    head = row["HEAD"]
    target = git(root, "rev-parse", "--verify", args.target + "^{commit}").decode().strip()

    def ancestor(a, b):
        return subprocess.run(["git", "-C", str(root), "merge-base", "--is-ancestor", a, b]).returncode == 0

    if not ancestor(head, target):
        if not args.integrated_range:
            raise ValueError("Supply the verified landed commit range for a squash or rebase")
        start, end = args.integrated_range
        base = git(root, "merge-base", head, start).decode().strip()
        original = patch_id(root, base, head)
        if not ancestor(start, end) or not ancestor(end, target) or not original or original != patch_id(root, start, end):
            raise ValueError("Landed changes do not match the task patch. Preserve this worktree for manual review")
    if git(path, "status", "--porcelain=v1", "--untracked-files=all"):
        raise ValueError("Tracked or untracked changes remain")
    ignored = git(path, "ls-files", "--others", "--ignored", "--exclude-standard", "--directory", "-z")
    if ignored:
        raise ValueError("Ignored files remain. Inventory and preserve evidence, then clean known disposable outputs explicitly")
    check = subprocess.run(["lsof", "-nP", "+D", str(path)], capture_output=True)
    if check.returncode != 1 or check.stdout or check.stderr:
        raise ValueError("Worktree has open files or process inspection was inconclusive")
    print(f"{'Remove' if args.apply else 'Would remove'} {path} and local branch {args.branch} at {head}")
    if args.apply:
        git(root, "worktree", "remove", str(path))
        git(root, "update-ref", "-d", branch, head)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    audit = commands.add_parser("audit")
    audit.add_argument("paths", type=Path, nargs="+")
    audit.add_argument("--repo", type=Path, action="append", default=[])
    check = commands.add_parser("check")
    check.add_argument("path", type=Path)
    check.add_argument("--min-gib", type=float, required=True)
    cleanup = commands.add_parser("close")
    cleanup.add_argument("--repo", type=Path, required=True)
    cleanup.add_argument("--worktree", type=Path, required=True)
    cleanup.add_argument("--branch", required=True)
    cleanup.add_argument("--target", required=True)
    cleanup.add_argument("--integrated-range", nargs=2, metavar=("START", "END"))
    cleanup.add_argument("--apply", action="store_true",
                         help="Confirm this task owns the worktree and all agents have stopped using it")
    args = parser.parse_args()
    try:
        if args.command == "close":
            close(args)
        elif args.command == "check":
            free = shutil.disk_usage(args.path).free / 2**30
            print(f"{args.path}: {free:.1f} GiB available")
            return int(free < args.min_gib)
        else:
            for repo in args.repo:
                rows = worktrees(repo)
                print(f"{repo}: {len(rows)} registered working copies")
                for row in rows:
                    path = Path(row["worktree"])
                    print(f"  {path}  node_modules={'yes' if (path / 'node_modules').is_dir() else 'no'}")
            return subprocess.call(["du", "-sh", *[str(p.resolve()) for p in args.paths]])
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Storage check stopped: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
