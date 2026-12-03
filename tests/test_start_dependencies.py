import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class StartDependenciesTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copy(Path(__file__).resolve().parents[1] / "start.sh", self.root)
        (self.root / "controlpanel_app.py").touch()
        (self.root / "requirements.txt").write_text("mkdocs>=1.6.0\n")
        bin_dir = self.root / "venv" / "bin"
        bin_dir.mkdir(parents=True)
        (bin_dir / "activate").write_text(f'export PATH="{bin_dir}:$PATH"\n')
        python = bin_dir / "python"
        python.write_text(
            '#!/bin/sh\n'
            'printf "%s\\n" "$*" >> "$MOCK_LOG"\n'
            'if [ "$1" = "-m" ] && [ "${MOCK_INSTALL_FAIL:-0}" = "1" ]; then exit 1; fi\n'
        )
        python.chmod(0o755)
        self.log = self.root / "calls.log"

    def run_start(self, fail=False):
        env = os.environ.copy()
        env["MOCK_LOG"] = str(self.log)
        env["MOCK_INSTALL_FAIL"] = "1" if fail else "0"
        return subprocess.run(
            ["bash", str(self.root / "start.sh")],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_existing_environment_installs_all_requirements_before_launch(self):
        result = self.run_start()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(
            self.log.read_text().splitlines(),
            [
                f"-m pip install -r {self.root / 'requirements.txt'}",
                f"{self.root / 'controlpanel_app.py'}",
            ],
        )

    def test_failed_install_prevents_launch(self):
        result = self.run_start(fail=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Failed to install dependencies", result.stdout)
        self.assertEqual(len(self.log.read_text().splitlines()), 1)


if __name__ == "__main__":
    unittest.main()
