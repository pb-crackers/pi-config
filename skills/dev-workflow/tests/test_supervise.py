import importlib.util
import json
import subprocess
import tempfile
import unittest
import uuid
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'supervise.py'
spec = importlib.util.spec_from_file_location('supervise', SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
REAL_RUN = subprocess.run


class SupervisionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.repo = self.root / 'repo'
        self.repo.mkdir()
        self.git('init', '-q')
        self.git('config', 'user.name', 'Test')
        self.git('config', 'user.email', 'test@example.invalid')
        self.source = self.repo / 'app.py'
        self.source.write_text('result = 1\n')
        self.git('add', 'app.py')
        self.git('commit', '-qm', 'fixture')
        self.task = self.root / 'task.md'
        self.task.write_text('Confirmed outcome: return 1. Merge permission absent.')
        self.context = self.root / 'checkpoint.json'
        self.context.write_text(json.dumps({'artifacts': [str(self.source)],
                                           'next_action': 'Run the integration checks'}))
        self.session = str(uuid.uuid4())
        self.calls = []
        self.alter = None
        self.decision = 'continue'

    def git(self, *args):
        return REAL_RUN(['git', '-C', str(self.repo), *args], check=True, capture_output=True)

    def cli(self, command, **kwargs):
        if command[0] != 'codex':
            return REAL_RUN(command, **kwargs)
        self.calls.append((command, kwargs))
        binding = json.loads(next(line.split(': ', 1)[1] for line in kwargs['input'].splitlines()
                                  if line.startswith('Binding (')))
        direction = dict(binding, decision=self.decision, reason='Source matches the confirmed task.',
                         evidence=[str(self.source) + ':1: result is 1'], next_action='Run integration checks')
        events = [{'type': 'thread.started', 'thread_id': self.session},
                  {'type': 'item.completed', 'item': {'type': 'agent_message', 'text': json.dumps(direction)}},
                  {'type': 'turn.completed'}]
        if self.alter:
            return self.alter(command, kwargs, events, direction)
        return subprocess.CompletedProcess(command, 0, '\n'.join(map(json.dumps, events)), '')

    def run_checkpoint(self, checkpoint='milestone-1', task=None, worktree=None):
        with patch.object(module.subprocess, 'run', side_effect=self.cli):
            return module.supervise(task or self.task, worktree or self.repo, self.context, checkpoint)

    def test_directions_resume_exact_session_and_bind_new_source(self):
        previous = None
        for number, decision in enumerate(('continue', 'revise', 'escalate'), 1):
            self.decision = decision
            self.source.write_text(f'result = {number}\n')
            result, ok = self.run_checkpoint(f'milestone-{number}')
            self.assertTrue(ok)
            self.assertEqual(result['direction']['decision'], decision)
            self.assertEqual(result['checkpoint'], f'milestone-{number}')
            self.assertEqual(result['candidate'], result['direction']['candidate'])
            self.assertEqual(result['session_id'], self.session)
            self.assertEqual(result['role'], 'supervisor')
            self.assertNotEqual(result['candidate'], previous)
            previous = result['candidate']
        self.assertNotIn('resume', self.calls[0][0])
        for command, kwargs in self.calls[1:]:
            self.assertEqual(command[command.index('resume') + 1], self.session)
            self.assertEqual(command[command.index('-s') + 1], 'read-only')
            self.assertNotIn('--last', command)
            self.assertNotIn('--model', command)
            self.assertFalse(kwargs.get('shell', False))
        self.assertEqual(result['round'], 3)

    def test_cross_task_worktree_and_role_states_rejected(self):
        result, _ = self.run_checkpoint()
        state = Path(result['artifacts']) / 'session.json'
        original = state.read_text()
        beta = self.root / 'beta.md'
        beta.write_text('Another task')
        directory = beta.with_suffix('') / 'supervision'
        directory.mkdir(parents=True)
        (directory / 'session.json').write_text(original)
        with self.assertRaisesRegex(ValueError, 'another task/worktree/role'):
            self.run_checkpoint(task=beta)
        other = self.root / 'other'
        self.git('worktree', 'add', '-qb', 'other-task', str(other))
        with self.assertRaisesRegex(ValueError, 'another task/worktree/role'):
            self.run_checkpoint(worktree=other)
        value = json.loads(original)
        value.pop('role')  # A copied old planning session is not a supervisor.
        state.write_text(json.dumps(value))
        with self.assertRaisesRegex(ValueError, 'another task/worktree/role'):
            self.run_checkpoint()
        self.assertEqual(len(self.calls), 1)

    def test_review_and_supervisor_conversations_are_separate(self):
        ponytail = self.root / 'ponytail.md'
        ponytail.write_text('Smallest complete design')
        context = self.root / 'plan.md'
        context.write_text('Plan source')
        review_id = str(uuid.uuid4())
        def planning(cmd, **kw):
            if cmd[0] != 'codex':
                return REAL_RUN(cmd, **kw)
            self.assertNotIn('resume', cmd)
            return subprocess.CompletedProcess(cmd, 0, '\n'.join(map(json.dumps, [
                {'type': 'thread.started', 'thread_id': review_id},
                {'type': 'item.completed', 'item': {'type': 'agent_message', 'text': 'Use existing API.'}},
                {'type': 'turn.completed'}])), '')
        with patch.object(module.subprocess, 'run', side_effect=planning):
            review, ok = module.transport.review(self.task, self.repo, context, ponytail)
        self.assertTrue(ok)
        result, ok = self.run_checkpoint()
        self.assertTrue(ok)
        self.assertNotIn('resume', self.calls[0][0])
        self.assertNotEqual(result['session_id'], review['session_id'])
        self.assertNotEqual(result['artifacts'], review['artifacts'])

    def test_mismatched_or_malformed_direction_cannot_continue(self):
        cases = [lambda d: d.update(candidate='old'), lambda d: d.update(checkpoint='old'),
                 lambda d: d.update(decision='approved'), lambda d: d.pop('next_action'),
                 lambda d: d.update(reason=' '), lambda d: d.update(evidence=[]),
                 lambda d: d.update(evidence=[{}])]
        for number, change in enumerate(cases):
            task = self.root / f'invalid-{number}.md'
            task.write_text('Invalid output fixture')
            def alter(cmd, kw, ev, dr):
                change(dr)
                ev[1]['item']['text'] = json.dumps(dr)
                return subprocess.CompletedProcess(cmd, 0, '\n'.join(map(json.dumps, ev)), '')
            self.alter = alter
            result, ok = self.run_checkpoint(task=task)
            self.assertFalse(ok)
            self.assertNotIn('direction', result)
            self.assertTrue(Path(result['response']).read_text())
            self.assertIn('validation_error', result)

    def test_partial_malformed_failed_cli_and_switched_session_are_failures(self):
        def variants(events):
            output = '\n'.join(map(json.dumps, events))
            return [(output + '\nnot-json', 0), (output + '\nnull', 0),
                    ('\n'.join(map(json.dumps, events[:-1])), 0),
                    (output + '\n{"type":"turn.failed"}', 0), (output, 1),
                    ('', 0)]
        for index in range(6):
            task = self.root / f'failed-{index}.md'
            task.write_text('Failed exchange')
            def alter(cmd, kw, ev, dr):
                output, code = variants(ev)[index]
                return subprocess.CompletedProcess(cmd, code, output, 'diagnostic')
            self.alter = alter
            result, ok = self.run_checkpoint(task=task)
            self.assertFalse(ok)
            self.assertNotIn('direction', result)
            self.assertTrue(list(Path(result['artifacts']).glob('*.events.jsonl')))
        self.alter = None
        first, _ = self.run_checkpoint()
        self.session = str(uuid.uuid4())
        result, ok = self.run_checkpoint()
        self.assertFalse(ok)
        self.assertEqual(first['session_id'], result['session_id'])

    def test_timeout_and_os_failure_preserve_evidence(self):
        def timeout(cmd, kw, ev, dr):
            raise subprocess.TimeoutExpired(cmd, 300, output=json.dumps(ev[0]).encode(), stderr=b'partial')
        self.alter = timeout
        result, ok = self.run_checkpoint()
        self.assertFalse(ok)
        self.assertEqual(result['session_id'], self.session)
        self.assertIn('timed out', next(Path(result['artifacts']).glob('*.stderr.log')).read_text())
        def missing(cmd, kw, ev, dr):
            raise OSError('codex unavailable')
        self.alter = missing
        result, ok = self.run_checkpoint()
        self.assertFalse(ok)
        self.assertEqual(result['round'], 2)
        self.assertEqual(result['session_id'], self.session)

    def test_changed_source_or_referenced_evidence_rejects_stale_direction(self):
        for number, kind in enumerate(('source', 'task', 'context')):
            task = self.root / f'stale-{number}.md'
            task.write_text('Stale fixture')
            path = {'source': self.source, 'task': task, 'context': self.context}[kind]
            original = path.read_text()
            def alter(cmd, kw, ev, dr):
                path.write_text(original + ' changed')
                return subprocess.CompletedProcess(cmd, 0, '\n'.join(map(json.dumps, ev)), '')
            self.alter = alter
            result, ok = self.run_checkpoint(task=task)
            self.assertFalse(ok)
            self.assertNotIn('direction', result)
            self.assertIn('Candidate changed', result['validation_error'])
            path.write_text(original)

    def test_changed_untracked_and_referenced_ignored_files_are_bound(self):
        untracked = self.repo / 'new.py'
        untracked.write_text('first')
        ignored = self.repo / 'secret-fixture'
        ignored.write_text('not-a-secret')
        (self.repo / '.gitignore').write_text('secret-fixture\n')
        self.context.write_text(json.dumps({'artifacts': [str(self.source), str(ignored)]}))
        first, ok = self.run_checkpoint()
        self.assertTrue(ok)
        untracked.write_text('second')
        second, ok = self.run_checkpoint()
        self.assertTrue(ok)
        ignored.write_text('changed')
        third, ok = self.run_checkpoint()
        self.assertTrue(ok)
        self.assertEqual(len({first['candidate'], second['candidate'], third['candidate']}), 3)

    def test_duplicate_lock_and_orphan_artifacts_are_preserved(self):
        directory = self.task.with_suffix('') / 'supervision'
        directory.mkdir(parents=True)
        lock = directory / 'running.lock'
        lock.write_text('owner')
        with self.assertRaises(FileExistsError):
            self.run_checkpoint()
        self.assertEqual(lock.read_text(), 'owner')
        lock.unlink()
        orphan = directory / 'round-001.events.jsonl'
        orphan.write_text('preserve')
        with self.assertRaisesRegex(ValueError, 'inspection/recovery'):
            self.run_checkpoint()
        self.assertEqual(orphan.read_text(), 'preserve')
        self.assertFalse(self.calls)

    def test_journal_inside_repository_does_not_invalidate_its_own_rounds(self):
        task = self.repo / 'Task.md'
        task.write_text('Task stored beside source')
        first, ok = self.run_checkpoint(task=task)
        self.assertTrue(ok)
        second, ok = self.run_checkpoint(task=task)
        self.assertTrue(ok)
        self.assertEqual(first['candidate'], second['candidate'])
        self.assertEqual(second['round'], 2)

    def test_committed_journal_does_not_make_returned_direction_stale(self):
        task = self.repo / 'Task.md'
        task.write_text('Task stored beside source')
        _, ok = self.run_checkpoint(task=task)
        self.assertTrue(ok)
        self.git('add', '.')
        self.git('commit', '-qm', 'Preserve first checkpoint journal')
        second, ok = self.run_checkpoint(task=task)
        self.assertTrue(ok)
        current = module.candidate(self.repo, self.context, [task, self.source],
                                   task.with_suffix('') / 'supervision')
        self.assertEqual(second['candidate'], current)
        third, ok = self.run_checkpoint(task=task)
        self.assertTrue(ok)
        self.assertEqual(second['candidate'], third['candidate'])

    def test_requires_real_artifacts_and_keeps_packet_as_data(self):
        for data in ({}, {'artifacts': []}, {'artifacts': ['relative']}, {'artifacts': ['/missing']}):
            self.context.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                self.run_checkpoint()
        marker = self.root / 'no-shell'
        self.context.write_text(json.dumps({'artifacts': [str(self.source)],
                                           'summary': f'$(touch {marker}) `touch {marker}`'}))
        _, ok = self.run_checkpoint()
        self.assertTrue(ok)
        self.assertFalse(marker.exists())
        self.assertIn('$(touch', self.calls[0][1]['input'])


if __name__ == '__main__':
    unittest.main()
