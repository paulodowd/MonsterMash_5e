"""Exercise the public game aid build without existing output or sibling data."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import pymupdf


class GameAids(unittest.TestCase):
    def test_clean_build(self):
        repo = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cards = root / 'tools'
            cards.mkdir()
            for folder in ('fonts', 'prototypes', 'reference'):
                shutil.copytree(repo / 'tools' / folder, cards / folder,
                                ignore=shutil.ignore_patterns('__pycache__'))
            for file in ('build.py', 'noncombat.json'):
                shutil.copyfile(repo / 'tools' / file, cards / file)
            aids = root / 'game-aids'
            shutil.copytree(repo / 'game-aids', aids, ignore=shutil.ignore_patterns('build'))
            result = subprocess.run([sys.executable, 'game-aids/generate.py', '--check'],
                                    cwd=root, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            output = aids / 'build'
            self.assertEqual(len(list(output.glob('*.pdf'))), 10)
            with pymupdf.open(output / 'Monster-Mash-Game-Aids-A5.pdf') as deck:
                self.assertEqual(len(deck), 14)
                self.assertEqual([item[2] for item in deck.get_toc()], list(range(1, 15, 2)))
                for i in range(6):
                    self.assertIn(f'{i+1}A', deck[2*i].get_text())
                    self.assertIn(f'{i+1}B', deck[2*i+1].get_text())
                self.assertIn('Bound Soul', deck[12].get_text())
                self.assertIn('Soul in Limbo', deck[13].get_text())
                rescue, shrine, soul = (
                    ' '.join(deck[i].get_text().split()) for i in (5, 11, 13)
                )
                for face in (rescue, soul):
                    self.assertIn('Binding and Reach take no action, bonus action or reaction', face)
                self.assertIn('subtracts 2 from its d6 now for advantage', rescue)
                self.assertIn('rolls Bind immediately', rescue)
                self.assertIn('No turns pass', soul)
                self.assertIn('Resolve the roll before checking for zero', soul)
                self.assertIn('Pay power costs immediately', shrine)
                for face in (rescue, soul):
                    self.assertIn('reset to 6 if above zero', face.lower())
                    self.assertIn('Pause until the next fight', face)
                    self.assertIn('brief retreat', face)
                    self.assertIn('Linger stays spent', face)
                self.assertIn('Once per death', soul)
                self.assertIn('At zero, no binding or reset', soul)
                self.assertIn('Finish attacks and effects', rescue)
                self.assertLess(rescue.index('Resolve claims or pass'), rescue.index('reset to 6'))
                self.assertIn('Melee knockout', rescue)
                self.assertIn('once for all', rescue)
                self.assertIn('Repeat Guide or Haunt', soul)
                self.assertIn('Volunteer outside combat', soul)
                bound = ' '.join(deck[12].get_text().split())
                self.assertIn('old body stays behind', bound)
                self.assertIn('Finish Multiattack first', bound)
                self.assertIn('Death ends unused claims', bound)
                self.assertIn('occupied bodies only', deck[0].get_text())
                self.assertIn('Last Survivor', deck[2].get_text())
                self.assertIn('A lower-CR body has the ideal trait', deck[8].get_text())
                self.assertIn('resume counting only in combat', shrine)
                self.assertIn('is optional', deck[0].get_text())
