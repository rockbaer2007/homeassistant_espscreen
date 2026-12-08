"""The fork's 5B packages must not mix an old PR with current components/fonts."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
sys.path.insert(0, str(ROOT / 'screen_manager/app'))
import core
import generate_entries


class WaveshareChannel(unittest.TestCase):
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

    def test_other_boards_keep_the_upstream_source(self):
        text = core.installation_yaml({'board': 'cyd', 'name': 'test-cyd', 'friendly_name': 'Test CYD'})
        self.assertIn('url: https://github.com/MaxGramser/homeassistant_espscreen', text)
        self.assertNotIn('rockbaer2007', text + generate_entries.package_entry('cyd'))


if __name__ == '__main__':
    unittest.main()
