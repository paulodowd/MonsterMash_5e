import unittest
from itertools import product
from roll_scene import TABLES, scene


class Noncombat(unittest.TestCase):
    def test_tables(self):
        self.assertEqual(list(TABLES), ['obstacle', 'complication', 'objective'])
        self.assertEqual([len(rows) for rows in TABLES.values()], [12, 12, 8])
        for rows in TABLES.values():
            for name, hint in rows:
                self.assertTrue(name.strip() and hint.strip())

    def test_combinations(self):
        rolls = product(range(1, 13), range(1, 13), range(1, 9))
        self.assertEqual(len({tuple(scene(r)) for r in rolls}), 1152)

    def test_furnace(self):
        lines = list(scene([3, 2, 8]))
        self.assertIn('Extreme heat', lines[0])
        self.assertIn('fragile object', lines[1])
        self.assertIn('living thing', lines[2])

    def test_invalid(self):
        for rolls in ([], [1, 1], [1]*4, [0, 1, 1], [13, 1, 1], [1, 13, 1], [1, 1, 9]):
            with self.assertRaises(ValueError):
                list(scene(rolls))
