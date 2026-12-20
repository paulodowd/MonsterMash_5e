import unittest
from prototypes.ranks import possession_rank, dc


class RankTests(unittest.TestCase):
    def test_ladder(self):
        for rank, cr in enumerate(['0','1/8','1/4','1/2', *range(1,31)]):
            self.assertEqual(possession_rank(cr), rank)
        self.assertEqual(possession_rank('1/8 (25 XP)'), 1)
        self.assertEqual(possession_rank('½'), 3)
        self.assertEqual(possession_rank('13 (10,000 XP)'), 16)

    def test_invalid(self):
        for cr in ('', '1/3', '1/0', -1, 'unknown'):
            with self.assertRaises(ValueError):
                possession_rank(cr)

    def test_table(self):
        gaps = range(-3,9)
        self.assertEqual([dc(i) for i in gaps], [2,2,3,5,7,9,11,13,15,17,19,20])
        self.assertEqual([dc(i,bind=True) for i in gaps], [2,3,5,7,9,11,13,15,17,19,20,20])
        for bind in [False, True]:
            self.assertEqual(dc(-33,bind=bind),2)
            self.assertEqual(dc(33,bind=bind),20)
