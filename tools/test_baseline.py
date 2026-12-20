"""Consistency checks for the saved experimental record."""
import csv
from pathlib import Path
import unittest

from arena import extract

ARENA = Path(__file__).resolve().parent / 'arena'


def rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))


class Baseline(unittest.TestCase):
    def test_inputs(self):
        names = [line.split()[0] for line in (ARENA/'profiles.txt').read_text().splitlines()]
        self.assertEqual(names, (ARENA/'pool').read_text().split())
        self.assertEqual(len(set(names)), 62)

    def test_srd_trial_counts(self):
        self.check_trial_counts(ARENA / 'srd')

    def test_trial_counts(self):
        self.check_trial_counts(ARENA)

    def check_trial_counts(self, folder):
        data = rows(folder / 'cells.csv')
        self.assertEqual(len(data), 774)
        self.assertEqual(len({x['seed'] for x in data}), 774)
        self.assertEqual(sum(int(x['trials']) for x in data), 7740000)
        for x in data:
            self.assertAlmostEqual(float(x['win']) + float(x['loss']), 1)
            self.assertLessEqual(float(x['clean']), float(x['win']))

    def test_srd_d20_summary(self):
        self.check_d20_summary(ARENA / 'srd')

    def test_d20_summary(self):
        self.check_d20_summary(ARENA)

    def check_d20_summary(self, folder):
        weights = dict(Solo=3, Pair=4, Trio=3, Pack=3, Escort=4, Band=3)
        data = rows(folder / 'cells.csv')
        summary = rows(folder / 'summary.csv')
        self.assertEqual(len(summary), 105)
        for s in summary:
            matches = [x for x in data if x['party']==s['party'] and x['mode']==s['mode']]
            self.assertCountEqual([x['formation'] for x in matches], list(weights))
            for field in list(s)[2:]:
                expected = sum(weights[x['formation']]*float(x[field]) for x in matches)/20
                self.assertAlmostEqual(float(s[field]), expected, delta=0.000000051)


class SrdProfiles(unittest.TestCase):
    def test_brown_bear_uses_printed_bonuses(self):
        # SRD 5.1 p. 369 prints +5 for both attacks.
        rows = (ARENA / 'profiles.txt').read_text().splitlines()
        self.assertIn('brown-bear 4 11 34 0 4 0 0 2 +5 1 8 +4 0 0 +5 2 6 +4 0 0', rows)

    def test_melee_choices(self):
        text = ('Armor Class 14 Hit Points 23 STR DEX CON INT WIS CHA 16 (+3) 8 (-1) '
                'Challenge 3 (700 XP) Multiattack. '
                'Ranged Weapon Attack: +2 to hit, range 60 ft. Hit: 4 piercing damage. '
                'Melee Weapon Attack: +5 to hit, reach 5 ft. Hit: 1 bludgeoning damage. '
                'Melee or Ranged Weapon Attack: +4 to hit, reach 5 ft. '
                'Hit: 2 (1d6 - 1) piercing damage, or 3 (1d8 - 1) piercing damage.')
        self.assertEqual(extract.profile('veteran', 6, text),
                         'veteran 6 14 23 -1 3 0 0 3 +5 0 0 1 0 1 +5 0 0 1 0 1 +4 1 6 -1 0 0')
        with self.assertRaisesRegex(ValueError, 'wrong CR'):
            extract.profile('veteran', 5, text)
        with self.assertRaisesRegex(ValueError, 'melee attack'):
            extract.profile('veteran', 6, text.replace('Hit:', 'Unknown:'))

    def test_reject_unreviewed_source(self):
        with self.assertRaisesRegex(ValueError, 'SRD 5.1 PDF'):
            extract.extract(ARENA / 'profiles.txt')
