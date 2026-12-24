"""The fork's 5B packages must not mix an old PR with current components/fonts."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
sys.path.insert(0, str(ROOT / 'screen_manager/app'))
import core
from firmware import Firmware, profile_meta, screen_package
import generate_entries


class WaveshareChannel(unittest.TestCase):
    def tearDown(self):
        core.set_channel(None)
        core.set_version(None)

    def test_new_5b_profile_and_package_use_the_same_source(self):
        text = core.installation_yaml({'board': 'waveshare5b', 'name': 'test-5b', 'friendly_name': 'Test 5B'})
        self.assertIn('url: https://github.com/rockbaer2007/homeassistant_espscreen', text)
        self.assertIn('ref: test/waveshare5b-tessera', text)
        self.assertIn('GITHUB_REF: "test/waveshare5b-tessera"', text)
        package = generate_entries.package_entry('waveshare5b')
        self.assertIn('url: https://github.com/rockbaer2007/homeassistant_espscreen.git', package)
        self.assertIn('https://raw.githubusercontent.com/rockbaer2007/homeassistant_espscreen/${GITHUB_REF}/fonts', package)
        self.assertIn('GITHUB_REF: "test/waveshare5b-tessera"', package)
        self.assertNotIn('refs/pull/421', text + package)
        meta = profile_meta(text)
        self.assertTrue(meta['screen'])
        self.assertEqual(meta['package'], 'packages/waveshare5b.yaml')

    def test_unrelated_forks_are_not_recognised_as_5b_profiles(self):
        self.assertFalse(screen_package({'url': core.WAVESHARE5B_REPO, 'files': ['packages/cyd.yaml']}))
        self.assertFalse(screen_package({'url': core.WAVESHARE5B_REPO + '-unrelated', 'files': ['packages/waveshare5b.yaml']}))

    def test_other_boards_keep_the_upstream_source(self):
        text = core.installation_yaml({'board': 'cyd', 'name': 'test-cyd', 'friendly_name': 'Test CYD'})
        self.assertIn('url: https://github.com/MaxGramser/homeassistant_espscreen', text)
        self.assertNotIn('rockbaer2007', text + generate_entries.package_entry('cyd'))

    def test_upstream_app_channels_do_not_redirect_the_5b_package(self):
        for channel in (None, 'main', 'dev'):
            with self.subTest(channel=channel):
                core.set_channel(channel)
                core.set_version('0.4.129')
                text = core.installation_yaml({'board': 'waveshare5b', 'name': 'test-5b', 'friendly_name': 'Test 5B'})
                self.assertIn('ref: test/waveshare5b-tessera', text)
                self.assertIn('GITHUB_REF: "test/waveshare5b-tessera"', text)

    def test_existing_profile_metadata_preserves_local_values(self):
        text = '''substitutions:
  DEVICE_NAME: existing-panel
  GRID_ROWS: "4"
esphome:
  name: ${DEVICE_NAME}
  friendly_name: Existing panel
packages:
  display:
    url: https://github.com/rockbaer2007/homeassistant_espscreen.git/
    ref: test/waveshare5b-tessera
    files: [packages/waveshare5b.yaml]
  local_overrides: !include existing-panel.local.yaml
api:
  encryption:
    key: test-only-existing-key
'''
        meta = profile_meta(text)
        self.assertTrue(meta['screen'])
        self.assertEqual(meta['node'], 'existing-panel')
        self.assertEqual(meta['package'], 'packages/waveshare5b.yaml')
        self.assertEqual(meta['api_key'], 'test-only-existing-key')
        self.assertEqual(meta['built_grid'], {'rows': 4})
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'existing-panel.yaml'
            path.write_text(text, encoding='utf-8')
            before = path.read_bytes()
            firmware = Firmware(folder, Path(folder) / 'data')
            self.assertFalse(firmware.set_branch(path.name, 'dev'))
            self.assertFalse(firmware.set_branch(path.name, 'screens-v0.4.129'))
            self.assertEqual(path.read_bytes(), before)

    def test_tested_hardware_values_and_alert_protection_remain(self):
        from profiles import board_values
        values = board_values('waveshare5b')
        for key, value in {'PANEL_W': '1024', 'PANEL_H': '600', 'LVGL_BUFFER_SIZE': '50%',
                           'CAN_STANDBY': 'true', 'DIM_BRIGHTNESS': '0', 'NIGHT_DIM_BRIGHTNESS': '0'}.items():
            self.assertEqual(str(values[key]), value)
        hardware = (ROOT / 'packages/hardware/parts/waveshare5b-alert-backlight.yaml').read_text()
        self.assertIn('id: !remove alert_flash', hardware)
        self.assertIn('no backlight blinks on this board', hardware)


if __name__ == '__main__':
    unittest.main()
