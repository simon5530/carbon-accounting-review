"""Static guardrails, not proof that a model browses or correctly interprets law."""
from pathlib import Path
import unittest
ROOT = Path(__file__).resolve().parents[1] / 'skill/carbon-accounting-review'
class SourceFreshnessTests(unittest.TestCase):
    def test_current_authority_gate_is_in_entrypoint(self):
        s=(ROOT/'SKILL.md').read_text()
        for marker in ['current official source','NOT ASSESSABLE','CURIA/EUR-Lex','cached summary']:
            self.assertIn(marker,s)
    def test_court_status_and_historical_period_are_separate(self):
        s=(ROOT/'references/sources.md').read_text()
        for marker in ['ECLI','Advocate General opinion','historical reporting period','access/as-of date','private client facts']:
            self.assertIn(marker,s)
    def test_no_frozen_legal_timetable_in_live_guidance(self):
        s=(ROOT/'references/ai-governance.md').read_text()
        for stale in ['Source check2026-11-22','Amended111(4)','Amended113(c)','2026/1744recital41']:
            self.assertNotIn(stale,s)
        self.assertIn('Historical synthetic scenarios',s)
        self.assertIn('never claim a live lookup occurred',s)
