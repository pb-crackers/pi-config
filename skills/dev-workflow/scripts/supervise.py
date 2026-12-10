#!/usr/bin/env python3
"""Inspect a meaningful task checkpoint in its dedicated read-only Codex session."""
import argparse
import hashlib
import importlib.util
import json
import subprocess
from pathlib import Path

# Loading by path also supports callers that import this entrypoint outside scripts/.
_spec = importlib.util.spec_from_file_location('plan_review_transport', Path(__file__).with_name('plan_review.py'))
transport = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(transport)


def git(worktree, *args):
    return subprocess.run(['git', '-C', str(worktree), *args],
                          capture_output=True, check=True).stdout


def candidate(worktree, context, artifacts, journal):
    """Bind directions to source plus referenced evidence, including uncommitted work."""
    digest = hashlib.sha256()
    def add(label, content):
        digest.update(label.encode() + b'\0' + str(len(content)).encode() + b'\0' + content)
    add('HEAD', git(worktree, 'rev-parse', 'HEAD'))
    paths = ['.']
    if journal.is_relative_to(worktree):
        paths.append(':(exclude,literal)' + journal.relative_to(worktree).as_posix())
    add('diff', git(worktree, 'diff', '--binary', 'HEAD', '--', *paths))
    for name in sorted(git(worktree, 'ls-files', '--others', '--exclude-standard', '-z').split(b'\0')):
        if not name:
            continue
        path = worktree / name.decode(errors='surrogateescape')
        # Our own journal is evidence of the exchange, not a change to its input.
        if path.resolve().is_relative_to(journal):
            continue
        add(str(path), path.read_bytes())
    for path in sorted(set([context, *artifacts])):
        add(str(path), path.read_bytes())
    return digest.hexdigest()


def supervise(task, worktree, context, checkpoint):
    task, worktree, context = (Path(p).resolve() for p in (task, worktree, context))
    if not task.is_file() or not checkpoint.strip():
        raise ValueError('Canonical task and nonempty checkpoint are required')
    if Path(git(worktree, 'rev-parse', '--show-toplevel').decode().strip()).resolve() != worktree:
        raise ValueError('Worktree must be the repository working root')
    repository = str(Path(git(worktree, 'rev-parse', '--path-format=absolute', '--git-common-dir').decode().strip()).resolve())
    packet = context.read_text()
    data = json.loads(packet)
    if not isinstance(data, dict) or not isinstance(data.get('artifacts'), list) or not data['artifacts']:
        raise ValueError('Context must be a JSON object with nonempty artifacts paths')
    artifacts = [task]
    for value in data['artifacts']:
        if not isinstance(value, str) or not Path(value).is_absolute() or not Path(value).is_file():
            raise ValueError('Every artifact must name a real absolute file path')
        artifacts.append(Path(value).resolve())
    directory = task.with_suffix('') / 'supervision'
    if context.is_relative_to(directory) or any(p.is_relative_to(directory) for p in artifacts):
        raise ValueError('Input artifacts must live outside the supervision journal')
    bound = candidate(worktree, context, artifacts, directory)
    rules = (Path(__file__).resolve().parents[1] / 'references' / 'supervision.md').read_text()
    binding = {'checkpoint': checkpoint, 'candidate': bound}
    def prompt(number):
        return (f'{rules}\n\n## Invocation identity\n'
                f'Canonical task: {task}\nRepository: {repository}\nWorking root: {worktree}\nRound: {number}\n'
                f'Binding (copy exactly into final JSON): {json.dumps(binding)}\n'
                f'Context source: {context}\n\n## Current checkpoint packet\n{packet}\n')
    def validate(message):
        direction = json.loads(message)
        if not isinstance(direction, dict) or direction.get('decision') not in ('continue', 'revise', 'escalate'):
            raise ValueError('Expected structured continue/revise/escalate direction')
        if any(direction.get(k) != v for k, v in binding.items()):
            raise ValueError('Direction belongs to a different checkpoint/candidate')
        for key in ('reason', 'next_action'):
            if not isinstance(direction.get(key), str) or not direction[key].strip():
                raise ValueError(f'Direction requires {key}')
        evidence = direction.get('evidence')
        if not isinstance(evidence, list) or not evidence or any(not isinstance(e, str) or not e.strip() for e in evidence):
            raise ValueError('Direction requires concrete evidence references')
        if candidate(worktree, context, artifacts, directory) != bound:
            raise ValueError('Candidate changed during supervision; rerun the checkpoint')
        return {'direction': direction}
    return transport.exchange(task, worktree, packet, directory, prompt, role='supervisor',
                              repository=repository, invocation=binding, validate=validate)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('task', 'worktree', 'context'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--checkpoint', required=True)
    args = parser.parse_args()
    try:
        result, success = supervise(args.task, args.worktree, args.context, args.checkpoint)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f'Supervision not completed: {exc}\n')
    print(json.dumps(result))
    return 0 if success else 1


if __name__ == '__main__':
    raise SystemExit(main())
