import unittest
from pathlib import Path
import yaml

import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from check import catalog


class Pack(unittest.TestCase):
    def test_manifest_and_credit(self):
        plugin = yaml.safe_load((ROOT / 'plugin.yaml').read_text(encoding='utf-8'))
        self.assertEqual(plugin['name'], 'hermes-thai-language-pack')
        self.assertEqual(plugin['provides_locales'][0]['endonym'], 'ภาษาไทย (Thai Language Pack)')
        self.assertEqual(plugin['provides_locales'][0]['id'], 'th')
        self.assertIn('Copyright (c) 2026 shoesroom13', (ROOT / 'LICENSE').read_text())
        self.assertIn('shoesroom13/hermes-lang-thai', (ROOT / 'README.md').read_text(encoding='utf-8'))

    def test_scheduled_job_actions_use_thai_not_cron_jargon(self):
        data = catalog(ROOT / 'locales/th.desktop.yaml')
        self.assertEqual(data['cron.newCron'], 'สร้างงานใหม่')
        for key, value in data.items():
            if key.startswith('cron.') and key not in {
                'cron.createDesc', 'cron.customHint', 'cron.emptyDescNew', 'cron.scheduleHints.custom'
            }:
                self.assertNotRegex(value, r'(?i)\bcron\b', key)

    def test_custom_schedule_label(self):
        data = catalog(ROOT / 'locales/th.desktop.yaml')
        self.assertEqual(data['cron.customScheduleLabel'], 'กำหนดเวลาเอง')

    def test_thai_actions_and_dynamic_fallback(self):
        data = catalog(ROOT / 'locales/th.desktop.yaml')
        for k in ('assistant.approval.allow', 'boot.ready', 'simplifiedAgents.settings'):
            self.assertRegex(data.get(k, ''), '[ก-๛]', k)
        self.assertNotIn('desktop.yoloSystem', data)
        self.assertNotIn('sidebar.projects.branchOff', data)
        self.assertIn('{0}', data['boot.crashNotice.rendererMessage'])
