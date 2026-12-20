"""Render prototypes and check each page against the approved visual baseline."""
import argparse
from pathlib import Path
import subprocess
import sys

import pymupdf as pdf

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'build'


def generate(source, check):
    name = source.stem.title().replace('_', '-')
    if source.stem == "gm_cards_a5":
        name = "GM-Cards-A5"
    if source.stem == "gm_noncombat_a5":
        name = "GM-Noncombat-A5"
    subprocess.run([sys.executable, str(source)], check=True)
    path = OUT / (name + '.pdf')
    with pdf.open(path) as doc, pdf.open(ROOT / 'reference' / path.name) as ref:
        if len(doc) != len(ref) or len(doc) % 2:
            raise ValueError(f'{name}: check the duplex page count')
        for i, page in enumerate(doc):
            dims = (105, 148) if name.endswith('A6') else (148, 210)
            if any(abs(pt * 25.4 / 72 - mm) > .05 for pt, mm in zip(page.rect[2:], dims)):
                raise ValueError(f'{name}: incorrect paper size')
            pix = page.get_pixmap(dpi=144)
            pix.save(OUT / f'{name}-{i+1}.png')
            if check and pix.samples != ref[i].get_pixmap(dpi=144).samples:
                raise ValueError(f'{name} page {i+1}: visual difference. Inspect build/ and reference/.')
        print(f'{path.name}: {len(doc)} pages' + (' matched' if check else ' rendered'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='require exact pixel equality at 144 dpi')
    options = parser.parse_args()
    for script in sorted((ROOT / 'prototypes').glob('*_a[56].py')):
        generate(script, options.check)
