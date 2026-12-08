"""Exercise skill installation without touching the user's agent configuration."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class SkillLinkInstallTests(unittest.TestCase):
    def test_installs_shared_agentation_idempotently_and_verifier_detects_missing_link(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = root / "repo"
            shutil.copytree(Path(__file__).parents[1], repo, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            home = root / "home"
            home.mkdir()
            agent = home / ".pi/agent"
            binary = root / "bin"
            binary.mkdir()
            # Stub only external package installation; run the real link installer/verifier.
            (binary / "pi").write_text("#!/bin/sh\nexit 0\n")
            (binary / "pi").chmod(0o755)
            settings = json.loads((repo / "settings.json").read_text())
            for value in settings["packages"]:
                name, version = value.removeprefix("npm:").rsplit("@", 1)
                target = agent / "npm/node_modules" / name / "package.json"
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(json.dumps({"version": version}))
            env = dict(os.environ, HOME=str(home), PI_CODING_AGENT_DIR=str(agent), CODEX_HOME=str(home / ".codex"), PATH=str(binary) + os.pathsep + os.environ["PATH"])
            def run(script):
                return subprocess.run(["bash", str(repo / script)], env=env, text=True, capture_output=True)
            for _ in range(2):
                result = run("install.sh")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            for directory in [agent / "skills", home / ".agents/skills", home / ".codex/skills"]:
                self.assertEqual((directory / "agentation").resolve(), (repo / "skills/agentation").resolve())
            self.assertFalse(list(home.rglob("*.backup.*")))
            (home / ".agents/skills/agentation").unlink()
            result = run("verify.sh")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("agentation", result.stderr)


if __name__ == "__main__":
    unittest.main()
