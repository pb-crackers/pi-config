import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("retire_frontend", Path(__file__).parents[1] / "scripts/retire-frontend-design.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class RetirementTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "skills/frontend-design"
        self.source.mkdir(parents=True)
        (self.source / "SKILL.md").write_bytes(b"original skill\n")
        self.archive = self.root / "outside-discovery"

    def test_preserves_content_and_only_removes_retired_lock_entry(self):
        lock = self.root / "lock.json"
        state = {"version": 3, "skills": {"frontend-design": {"source": "original"}, "other": {"source": "keep"}}, "dismissed": ["keep"]}
        original = json.dumps(state).encode()
        lock.write_bytes(original)
        saved = module.retire(self.source, self.archive, lock)
        self.assertFalse(self.source.exists())
        self.assertEqual((saved / "skill/SKILL.md").read_bytes(), b"original skill\n")
        self.assertEqual((saved / "skill-lock-before.json").read_bytes(), original)
        state["skills"].pop("frontend-design")
        self.assertEqual(json.loads(lock.read_text()), state)
        self.assertEqual((saved / "origin.txt").read_text().strip(), str(self.source))

    def test_repeat_is_noop_and_preserves_first_archive(self):
        saved = module.retire(self.source, self.archive)
        self.assertIsNone(module.retire(self.source, self.archive))
        self.assertEqual(list(self.archive.iterdir()), [saved])

    def test_preserves_symlink_and_does_not_move_target(self):
        target = self.root / "original"
        self.source.rename(target)
        self.source.symlink_to(target, target_is_directory=True)
        saved = module.retire(self.source, self.archive)
        self.assertTrue((saved / "skill").is_symlink())
        self.assertEqual((saved / "skill").resolve(), target.resolve())
        self.assertEqual((target / "SKILL.md").read_bytes(), b"original skill\n")

    def test_invalid_lock_leaves_skill_in_place(self):
        lock = self.root / "lock.json"
        lock.write_text("invalid json")
        with self.assertRaises(json.JSONDecodeError):
            module.retire(self.source, self.archive, lock)
        self.assertTrue((self.source / "SKILL.md").exists())
        self.assertFalse(self.archive.exists())

    def test_refuses_unrelated_skill(self):
        with self.assertRaises(ValueError):
            module.retire(self.root / "other", self.archive)


if __name__ == "__main__":
    unittest.main()
