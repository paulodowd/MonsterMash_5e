# SPDX-License-Identifier: GPL-3.0-only
"""Rebuild the GM and Soul cards from the public layouts and local assets."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

import pymupdf

HERE = Path(__file__).resolve().parent
CARDS = HERE.parent / 'tools'
OUTPUT = HERE / 'build'
DECK = 'Monster-Mash-Game-Aids-A5.pdf'
# One title per duplex card, in print order.
SETS = {
    'GM-Cards-A5.pdf': ('GM-1-Encounter', 'GM-2-Composition', 'GM-3-Recovery'),
    'GM-Noncombat-A5.pdf': ('GM-4-Obstacle', 'GM-5-Complication', 'GM-6-Objective'),
    'Soul-Card-A5.pdf': ('Soul',),
}


def compare(actual, expected):
    with pymupdf.open(actual) as result, pymupdf.open(expected) as reference:
        if len(result) != len(reference):
            raise ValueError(f'{actual.name}: unexpected page count')
        for i, page in enumerate(result):
            if page.get_pixmap(dpi=144).samples != reference[i].get_pixmap(dpi=144).samples:
                raise ValueError(f'{actual.name} page {i+1} differs from {expected}')


def generate(check):
    # Use the original renderers, including the scene tables and shared DC rules.
    cmd = [sys.executable, str(CARDS / 'build.py')]
    subprocess.run(cmd + (['--check'] if check else []), check=True)
    OUTPUT.mkdir(exist_ok=True)
    bookmarks = []
    with pymupdf.open() as deck:
        for filename, titles in SETS.items():
            source = CARDS / 'build' / filename
            shutil.copyfile(source, OUTPUT / filename)
            with pymupdf.open(source) as group:
                if len(group) != len(titles) * 2:
                    raise ValueError(f'{filename}: expected {len(titles)} pairs of faces')
                for i, title in enumerate(titles):
                    bookmarks.append([1, title.replace('-', ' '), len(deck) + 2*i + 1])
                    if len(titles) > 1:
                        path = OUTPUT / (title + '-A5.pdf')
                        with pymupdf.open() as card:
                            card.insert_pdf(group, from_page=2*i, to_page=2*i+1)
                            card.save(path, no_new_id=True)
                        if check:
                            compare(path, HERE / path.name)
                deck.insert_pdf(group)
            if check:
                compare(OUTPUT / filename, HERE / filename)
        deck.set_toc(bookmarks)
        deck.set_metadata({'title': 'Monster Mash | GM and Soul cards'})
        deck.save(OUTPUT / DECK, no_new_id=True)
    if check:
        compare(OUTPUT / DECK, HERE / DECK)
    print(f'{len(bookmarks)} duplex cards in {OUTPUT}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true',
                        help='compare rendered pages with the references and distributed PDFs')
    generate(parser.parse_args().check)
