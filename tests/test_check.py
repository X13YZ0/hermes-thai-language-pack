import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


class CatalogDiff(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.ref = Path(tmp.name)
        self.pack = self.ref / 'locales'
        self.pack.mkdir()
        self.write('en.yaml', 'chat:\n  greet: Hi {name}\n')
        self.write('_keys.tui.json', '["title"]')
        self.write('_keys.desktop.json', '{"keys":["start", "new.key"]}')
        self.write('locales/th.yaml', 'chat.greet: สวัสดี {name}')
        self.write('locales/th.tui.yaml', 'title: ชื่อ')
        self.write('locales/th.desktop.yaml', 'start: เริ่ม\nold: เก่า')

    def write(self, name, body):
        (self.ref / name).write_text(body, encoding='utf-8')

    def check(self, *opts):
        return subprocess.run([sys.executable, str(ROOT / 'tools/check.py'),
                               '--reference', str(self.ref), '--locales', str(self.pack),
                               '--json', *opts], capture_output=True, encoding='utf-8')

    def test_changed_catalog(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)
        delta = json.loads(result.stdout)
        self.assertEqual(delta['desktop']['missing'], ['new.key'])
        self.assertEqual(delta['desktop']['obsolete'], ['old'])
        self.assertEqual(delta['tui']['matched'], 1)
        self.assertEqual(delta['core']['matched'], 1)
        self.assertEqual(self.check('--strict').returncode, 1)

    def test_new_core_and_tui_keys_are_listed(self):
        self.write('en.yaml', 'chat.greet: Hi {name}\nchat.new: New')
        self.write('_keys.tui.json', '["title", "more"]')
        delta = json.loads(self.check().stdout)
        self.assertEqual(delta['core']['missing'], ['chat.new'])
        self.assertEqual(delta['tui']['missing'], ['more'])

    def test_reviewed_desktop_names_must_not_change(self):
        key = 'redesign.overviewActions.disconnectedTitle'
        self.write('_keys.desktop.json', json.dumps({'keys': [key]}))
        for wrong in ['{wrong}', 'ไม่มีชื่อ', '{0}', '{name} {name}']:
            with self.subTest(wrong=wrong):
                self.write('locales/th.desktop.yaml', f'{key}: "{wrong} ขาดการเชื่อมต่อ"')
                result = self.check()
                self.assertEqual(result.returncode, 1)
                self.assertEqual(json.loads(result.stdout)['desktop']['format_errors'], [key])
        self.write('locales/th.desktop.yaml', key + ': "{name} ขาดการเชื่อมต่อ"')
        self.assertEqual(self.check().returncode, 0)

    def test_invalid_yaml_is_not_silently_counted(self):
        for bad in ['a: foo\na: bar', 'a.b: hi\na:\n  b: foo', 'a: false',
                    'b: [x, y]', 'a: " "', 'on: test', '{}', 'no mapping']:
            with self.subTest(bad=bad):
                self.write('locales/th.yaml', bad)
                result = self.check()
                self.assertEqual(result.returncode, 2)
                self.assertIn('th.yaml', result.stderr)

    def test_changed_placeholder_fails_even_without_strict(self):
        self.write('locales/th.yaml', 'chat.greet: สวัสดี {wrong}')
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)['core']['format_errors'], ['chat.greet'])
