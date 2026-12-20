"""Synthetic math/contract reference models; NOT execution of a model/skill or proof of its behavior."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / 'skill/carbon-accounting-review'


def verdict(reviewed, evidence, consistent):
    """Reference decision contract, not a carbon evaluator."""
    if not reviewed:
        return 'NOT REVIEWED'
    if not evidence:
        return 'NOT ASSESSABLE'
    return 'PASS' if consistent else 'ISSUE'


class InvariantModels(unittest.TestCase):
    def test_status_truth_table(self):
        expected = ['NOT REVIEWED'] * 4 + ['NOT ASSESSABLE'] * 2 + ['ISSUE', 'PASS']
        self.assertEqual([verdict(*x) for x in product((False, True), repeat=3)], expected)

    def test_arithmetic_pass_never_proves_contract_eligibility(self):
        for factor in (0, 1, 2):
            self.assertEqual(100 * factor, sum([factor] * 100))
            self.assertEqual(verdict(True, False, True), 'NOT ASSESSABLE')

    def test_unit_scaling_exact_rational_bounded_domain(self):
        for q, factor in product(range(101), range(21)):
            q_kwh = Fraction(q)
            f_kg_per_kwh = Fraction(factor, 10)
            tonnes_from_kwh = q_kwh * f_kg_per_kwh / 1000
            tonnes_from_mwh = (q_kwh / 1000) * (f_kg_per_kwh * 1000) / 1000
            self.assertEqual(tonnes_from_kwh, tonnes_from_mwh)

    def test_zero_and_missing_are_not_interchangeable(self):
        values = [0, None]
        known_subtotal = sum(x for x in values if x is not None)
        self.assertEqual(known_subtotal, 0)
        self.assertFalse(all(x is not None for x in values))

    def test_independent_identical_records_are_not_duplicates(self):
        records = [('site-a', 10), ('site-b', 10)]
        self.assertEqual(sum(v for _, v in records), 20)
        self.assertEqual(sum(set(v for _, v in records)), 10)
        self.assertEqual(len(dict(records)), 2)

    def test_double_gwp_and_allocation_counterexamples(self):
        self.assertNotEqual(10, 10 * 28)
        self.assertEqual(100 * Fraction(1, 2), 50)
        self.assertNotEqual(100 * Fraction(1, 2), 100 * Fraction(1, 2) ** 2)

    def test_alternative_scope2_and_gross_counterexamples(self):
        views = {'location-based': 10, 'market-based': 4}
        self.assertNotIn(sum(views.values()), views.values())
        gross, offsets = 100, 20
        self.assertNotEqual(gross, gross - offsets)

    def test_delta_ambiguity_and_zero_denominator(self):
        previous, current = 100, 80
        delta = current - previous
        self.assertEqual(Fraction(delta, previous) * 100, -20)
        operational_reduction = 20
        divested_source = 20
        self.assertEqual(previous - operational_reduction, previous - divested_source)
        with self.assertRaises(ZeroDivisionError):
            Fraction(current, 0)

    def test_cache_url_alone_is_insufficient(self):
        old = ('official-source', 'edition-a', 'period-a', 'asof-a')
        new = ('official-source', 'edition-b', 'period-a', 'asof-b')
        self.assertEqual(old[0], new[0])
        self.assertNotEqual(old, new)
        cache = {old: 'inspected-a'}
        self.assertNotIn(new, cache)

    def test_entrypoint_half_size_and_necessary_connections(self):
        # v1.1.2 UTF-8 baseline; tools/content_metrics.py independently reads the tag.
        baseline_bytes = 9209
        after = (PKG / 'SKILL.md').read_bytes()
        self.assertLessEqual(len(after) * 2, baseline_bytes)
        text = after.decode()
        for marker in ['SECURITY.md', 'references/sources.md', 'references/invariants.md',
                       'references/taiwan.md', 'references/ai-governance.md',
                       'templates/review-report.md', 'NOT ASSESSABLE', 'NOT REVIEWED',
                       'Missing is unknown', 'never additive', 'contractual-eligibility']:
            self.assertIn(marker, text)

    def test_explicit_invariant_ids_and_evidence_limits(self):
        text = (PKG / 'references/invariants.md').read_text()
        for n in range(1, 15):
            self.assertIn('I%02d' % n, text)
        for marker in ['not an exhaustive proof', 'not a measured runtime speedup',
                       'UTF-8 bytes are not tokens', 'same immutable bytes', 'record multiplicity']:
            self.assertIn(marker, text)
        allow = json.loads((ROOT / 'skill-files.json').read_text())
        self.assertIn('references/invariants.md', allow)


if __name__ == '__main__':
    unittest.main()
