"""Offline regression tests for both generation modes."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import pymupdf

import generate_cards as cards


class DeckTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.out = self.root / 'deck'
        self.src = self.root / 'sample.md'
        self.text = cards.GIANT_RAT.read_text(encoding='utf-8')
        self.src.write_text(self.text.replace('Giant Rat', 'Test Creature'), encoding='utf-8')

    def assert_credit(self, page):
        spans = [span for block in page.get_text('dict')['blocks']
                 for line in block['lines'] for span in line['spans']]
        credit = [span for span in spans if span['size'] < 9 and 'personal use only' not in span['text']]
        self.assertEqual(credit[0]['text'], 'Attribution:')
        self.assertEqual(' '.join(s['text'] for s in credit[1:-1]), cards.style.CREDIT)
        self.assertEqual(credit[-1]['text'], cards.style.MODIFICATION)
        for span in credit:
            self.assertAlmostEqual(span['size'], 8, places=3)

    def test_bundled_cards(self):
        cards.generate([], self.out)
        with pymupdf.open(self.out / 'SRD-5.1.pdf') as deck:
            self.assertEqual(len(deck), 8)
            for i, name in enumerate(['Brown Bear', 'Giant Rat', 'Rat', 'Wolf']):
                self.assertIn(name, deck[2*i].get_text())
                line = cards.style.DESCRIPTIONS[name]
                self.assertEqual(deck[2*i].get_text().count(line), 1)
                self.assertNotIn(line, deck[2*i+1].get_text())
                self.assertNotIn('Attribution:', deck[2*i].get_text())
                self.assert_credit(deck[2*i+1])
            self.assertIn('25 XP', deck[2].get_text())
            self.assertIn('1/8', deck[2].get_text())

    def test_modified_fixture_is_not_srd(self):
        with patch.object(cards, 'GIANT_RAT', self.src):
            with self.assertRaisesRegex(ValueError, 'reviewed'):
                cards.generate([], self.out)
        self.assertFalse(self.out.exists())

    def test_batch_marks_even_self_declared_srd(self):
        cards.generate([self.src, cards.GIANT_RAT], self.out)
        with pymupdf.open(self.out / 'Personal-use-only.pdf') as deck:
            self.assertEqual(len(deck), 4)
            for i in (0, 1):
                page = deck[i]
                self.assertNotIn('Attribution:', page.get_text())
                self.assertNotIn('Reformatted for Monster Mash', page.get_text())
                notices = [s for b in page.get_text('dict')['blocks']
                           for line in b['lines'] for s in line['spans']
                           if s['text'] == 'Non-SRD, for personal use only']
                self.assertEqual(len(notices), 1)
                self.assertAlmostEqual(notices[0]['size'], 8, places=3)
            for i in (2, 3):
                self.assertIn('SRD 5.1, for personal use only', deck[i].get_text())
                self.assertNotIn('Non-SRD', deck[i].get_text())
            self.assert_credit(deck[3])
            self.assertIn('Test Creature', deck[0].get_text())
        with self.assertRaisesRegex(ValueError, 'already exists'):
            cards.generate([self.src], self.out)

    def test_reject_public_destination_through_link(self):
        link = self.root / 'link'
        link.symlink_to(cards.ROOT, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'outside'):
            cards.generate([self.src], link / 'build/test')

    def test_personal_description(self):
        line = 'A slender shadow pauses to listen.'
        self.src.write_text(self.text.replace('layout: creature', 'description: ' + line), encoding='utf-8')
        cards.generate([self.src], self.out)
        with pymupdf.open(self.out / 'Personal-use-only.pdf') as deck:
            self.assertEqual(deck[0].get_text().count(line), 1)
            self.assertNotIn(line, deck[1].get_text())
            self.assertNotIn(cards.style.DESCRIPTIONS['Giant Rat'], deck[0].get_text())
            self.assertIn(cards.PERSONAL, deck[0].get_text())

    def test_description_overflow(self):
        self.src.write_text(self.text.replace('layout: creature', 'description: ' + 'long ' * 80),
                            encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'description must fit'):
            cards.generate([self.src], self.out)
        self.assertFalse(self.out.exists())

    def test_invalid_fields(self):
        for line in ('name: second', 'extra: [nested]', 'extra: !!python/object:thing {}'):
            with self.subTest(line=line), self.assertRaises(ValueError):
                cards.parse(self.text.replace('layout: creature', line))

    def test_supplement_and_overflow(self):
        rules = ''.join(f'\n\n**Rule {i}.** Do something.' for i in range(12))
        self.src.write_text(self.text + rules, encoding='utf-8')
        cards.generate([self.src], self.out)
        with pymupdf.open(self.out / 'Personal-use-only.pdf') as deck:
            self.assertEqual(len(deck), 4)
            self.assertIn('Rule 11', deck[2].get_text())
            for page in deck:
                self.assertIn(cards.PERSONAL, page.get_text())
        self.src.write_text(self.text + '\n\n**Huge.** ' + 'word ' * 1000, encoding='utf-8')
        failed = self.root / 'failed'
        with self.assertRaisesRegex(ValueError, 'overflow in Huge'):
            cards.generate([cards.GIANT_RAT, self.src], failed)
        self.assertFalse(failed.exists())
