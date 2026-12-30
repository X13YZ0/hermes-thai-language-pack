from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class Release(unittest.TestCase):
    def test_archive_only_contains_pack_and_attribution(self):
        with tempfile.TemporaryDirectory() as path:
            dest = Path(path) / 'th.zip'
            result = subprocess.run([sys.executable, str(ROOT / 'tools/package.py'), str(dest)],
                                    capture_output=True, encoding='utf-8')
            self.assertEqual(result.returncode, 0, result.stderr)
            with zipfile.ZipFile(dest) as archive:
                expected = {'LICENSE', 'README.md', 'plugin.yaml', 'locales/th.yaml',
                            'locales/th.tui.yaml', 'locales/th.desktop.yaml'}
                self.assertEqual(set(archive.namelist()), expected)
                for name in expected:
                    self.assertEqual(archive.read(name), (ROOT / name).read_bytes())
