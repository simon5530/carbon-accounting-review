"""Static guidance/fixture regressions, NOT model behavior or legal certification."""
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / 'skill/carbon-accounting-review'

class TaiwanGuidanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guide = (PKG / 'references/taiwan.md').read_text()
        cls.cases = json.loads((PKG / 'examples/taiwan-cases.json').read_text())

    def test_entrypoint_and_method_are_connected(self):
        for name in ['SKILL.md', 'references/sources.md', 'references/method-review.md']:
            self.assertIn('taiwan.md', (PKG / name).read_text())
        self.assertIn('If Taiwan is in scope', (PKG / 'templates/review-report.md').read_text())

    def test_official_sources_and_freshness(self):
        for value in ['https://cfp.moenv.gov.tw/webpage/Index.aspx', 'O0020142', 'GL005954',
                      'GuideAndCalculation_02.aspx', 'current official-source gate', 'applicable reporting period']:
            self.assertIn(value, self.guide)

    def test_scope_gates_and_non_taiwan_case(self):
        for value in ['Organizational GHG', 'Product footprint or Taiwan label', 'PCR development',
                      'Coefficient use versus database admission', 'not export a Taiwan program rule globally']:
            self.assertIn(value, self.guide)
        case = next(c for c in self.cases['cases'] if c['id'] == 'TW11')
        self.assertEqual(case['expectedStatus'], 'NOT REVIEWED')

    def test_dqr_not_inventory_cutoff(self):
        for value in ['at least 80%', 'not permission to omit the remaining 20%',
                      "manual's conversion table and formula", 'DQR calculation NOT ASSESSABLE',
                      'normalizing over the assessed share']:
            self.assertIn(value, self.guide)

    def test_grades_not_assurance_and_admission_routes(self):
        for value in ['five evidence routes', '(3) unverified value with inventory',
                      '(4) official/exclusively representative structural data',
                      'provisional high-quality', 'does not authorize this skill',
                      'Experts can adjust self-assessment', 'unverified-data admission route']:
            self.assertIn(value, self.guide)

    def test_age_downstream_and_factor_alternatives(self):
        for value in ['three years is not automatic expiry', 'Downstream users reassess',
                      'official database is not the only permitted source',
                      'Entry boundaries do not truncate', 'fuel goods state actual covered lifecycle stages']:
            self.assertIn(value, self.guide)

    def test_rounding_and_registration_separation(self):
        for value in ['rounded to an integer', 'tonnes CO2e rounded to three decimal places',
                      'three decimal places in the mantissa',
                      'registration and verification coverage separately']:
            self.assertIn(value, self.guide)

    def test_privacy_and_no_unearned_current_or_approval_claim(self):
        for value in ['never infer it from authority to review privately',
                      'not automatic fetch instructions', 'not proof it remains the latest edition',
                      'Never certify a product, guarantee admission, submit a filing or publish client data']:
            self.assertIn(value, self.guide)

    def test_synthetic_fixture_completeness(self):
        self.assertIs(self.cases['synthetic'], True)
        self.assertIn('no model trial', self.cases['purpose'])
        cases = self.cases['cases']
        self.assertEqual({c['id'] for c in cases}, {'TW%02d' % n for n in range(1,17)})
        for case in cases:
            self.assertEqual(set(case), {'id','input','expectedStatus','expectedFinding','source'})
            self.assertIn(case['expectedStatus'], {'ISSUE','NOT ASSESSABLE','NOT REVIEWED'})
            for key in ['input','expectedFinding','source']:
                self.assertGreater(len(case[key]), 10)

    def test_package_and_release_metadata(self):
        allow = json.loads((ROOT / 'skill-files.json').read_text())
        self.assertIn('references/taiwan.md', allow)
        self.assertIn('examples/taiwan-cases.json', allow)
        self.assertEqual(len(allow), 21)
        self.assertIn('Version: 1.2.0', (PKG / 'SKILL.md').read_text())
        self.assertIn('## 1.1.2 — 2026-12-13', (PKG / 'CHANGELOG.md').read_text())

if __name__ == '__main__':
    unittest.main()
