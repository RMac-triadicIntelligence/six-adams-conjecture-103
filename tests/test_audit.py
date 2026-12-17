import importlib.util
import itertools
import unittest
from fractions import Fraction
from pathlib import Path

module = importlib.util.spec_from_file_location('audit', Path(__file__).resolve().parents[1] / 'audit.py')
a = importlib.util.module_from_spec(module)
module.loader.exec_module(a)


class AuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = a.read_csv(a.DATA / 'eukprot.csv')
        cls.ids = (a.DATA / 'roster.txt').read_text().splitlines()
        cls.outputs = a.compute()

    def test_roster(self):
        a.validate_roster(self.ids, list(reversed(self.rows)))
        template = a.read_csv(a.DATA / 'calls_template.csv')
        self.assertEqual([r['eukprot_v3_id'] for r in template], self.ids)
        self.assertTrue(all(all(v == '' for v in list(r.values())[1:]) for r in template))

    def test_duplicate_missing_and_bad_metadata(self):
        cases = [self.rows[:-1], self.rows[1:] + [self.rows[1]],
                 [dict(self.rows[0], complete_pct='101')] + self.rows[1:]]
        for invalid in cases:
            with self.assertRaises(ValueError):
                a.validate_roster(self.ids, invalid)

    def test_all_small_rosters(self):
        for pairs in range(1, 5):
            for singles in range(1, 5):
                n = pairs + singles
                for b in range(n+1):
                    direct = {sum(i < pairs for i in chosen)
                              for chosen in itertools.combinations(range(n), b)}
                    self.assertEqual({t[0] for t in a.tables(pairs, singles, b)}, direct)

    def test_distinct_labels_bruteforce(self):
        for names in ('AABCD', 'AAABBCC', 'ABCDEF', 'AAAAA'):
            for n in range(len(names)+1):
                brute = min(len(set(x)) for x in itertools.combinations(names, n))
                self.assertEqual(brute, a.min_labels(a.Counter(names), n))

    def test_overlap_and_reversal(self):
        states = set(a.tables(36, 8, 28))
        self.assertEqual(len(states), 165)
        self.assertEqual(sorted({s[0] for s in states}), list(range(20, 29)))
        gap = lambda k: Fraction(k, 36) - Fraction(28-k, 8)
        self.assertEqual(gap(22), Fraction(-5, 36))
        self.assertEqual(gap(23), Fraction(1, 72))
        self.assertEqual(sum(gap(t[0]) > 0 for t in states), 119)

    def test_independent_limits(self):
        self.assertEqual(self.outputs['bounds.csv'][1:], [
            ['K among carriers', 28, 18, 11, 14], ['pair and K', 20, 10, 3, 6]])
        self.assertEqual(self.outputs['alignment.csv'][2], [1, 19, 9, 5])
        self.assertIn([70, 32, 8, 3], self.outputs['completeness.csv'])
        self.assertIn([80, 22, 0, 0], self.outputs['completeness.csv'])

    def test_search_controls(self):
        self.assertEqual(self.outputs['workbench.csv'][1:],
                         [['adams', 900, 1152, 192, 192, 104, 9],
                          ['ten_percent', 772, 1152, 192, 192, 100, 9],
                          ['uniform', 1117, 1152, 192, 192, 92, 9],
                          ['neutral', 531, 1152, 189, 192, 110, 9]])


if __name__ == '__main__':
    unittest.main()
