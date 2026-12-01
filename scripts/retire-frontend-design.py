#!/usr/bin/env python3
"""Move the superseded skill outside discovery, preserving content and provenance."""
import argparse
import json
from pathlib import Path
import shutil
import tempfile


def retire(source, archive_root, lock=None):
    source, archive_root = Path(source).absolute(), Path(archive_root)
    if source.name != "frontend-design":
        raise ValueError("Only frontend-design can be retired by this helper")
    if not source.exists() and not source.is_symlink():
        return None
    lock = Path(lock) if lock else None
    before = lock.read_bytes() if lock and lock.exists() else None
    state = json.loads(before) if before is not None else None
    if state is not None and (not isinstance(state, dict) or not isinstance(state.get("skills", {}), dict)):
        raise ValueError("Unexpected skill-lock shape; preserve it and inspect before retirement")
    archive_root.mkdir(parents=True, exist_ok=True)
    archive = Path(tempfile.mkdtemp(prefix="frontend-design-", dir=archive_root))
    (archive / "origin.txt").write_text(str(source) + "\n")
    if before is not None:
        (archive / "skill-lock-before.json").write_bytes(before)
    shutil.move(str(source), str(archive / "skill"))
    if state is not None and "frontend-design" in state.get("skills", {}):
        if lock.read_bytes() != before:
            raise RuntimeError(f"Skill preserved at {archive}; lock changed concurrently, reconcile it before updating")
        del state["skills"]["frontend-design"]
        temporary = lock.with_name(lock.name + ".pi-config-tmp")
        temporary.write_text(json.dumps(state, indent=2) + "\n")
        temporary.replace(lock)
    return archive


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("archive_root")
    parser.add_argument("--lock")
    args = parser.parse_args()
    result = retire(args.source, args.archive_root, args.lock)
    if result:
        print(f"Retired frontend-design; preserved at {result}")
