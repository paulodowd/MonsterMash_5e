"""Extract the encounter study's melee profiles from the official SRD 5.1 PDF."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import sys

import pymupdf

HERE = Path(__file__).resolve().parent
SRD_SHA256 = '2504d2a0abb0a4d491a939be4f17910a2dde0312570ab8d208080225ccf0a1f0'
RATINGS = ('0', '1/8', '1/4', '1/2', '1', '2', '3', '4', '5', '6', '7')

# Positions among melee attacks in the SRD, in the order used by the study.
MULTI = {
    **dict.fromkeys(('giant-badger', 'black-bear', 'brown-bear', 'hippogriff',
                     'giant-eagle', 'polar-bear', 'griffon', 'owlbear', 'ettin'), (0, 1)),
    **dict.fromkeys(('ape', 'thug', 'scout', 'animated-armor', 'knight',
                     'giant-ape', 'stone-giant', 'hill-giant'), (0, 0)),
    'veteran': (0, 0, 1),
    'bandit-captain': (0, 0, 1),
    'gladiator': (0, 0, 0),
}


def lines(page):
    """Read the left column before the right, omitting the running footer."""
    rows = []
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines', []):
            x, y = line['bbox'][:2]
            spans = line['spans']
            text = ' '.join(''.join(s['text'] for s in spans).split())
            if text and y < 740:
                rows.append((x > 301, round(y, 1), x, spans[0], text.replace('−', '-').replace('–', '-')))
    for _, _, _, span, text in sorted(rows, key=lambda row: row[:3]):
        yield span['font'], round(span['size'], 1), text


def stat_blocks(doc, wanted):
    # Blocks can span columns and pages. Body prose starts in another font.
    blocks = {}
    current = None
    # Animated Armor (p. 263) is the first selected entry in this edition.
    for page in doc.pages(263 - 1, len(doc)):
        for font, size, text in lines(page):
            if size == 12 or not font.startswith('Calibri'):
                current = None
                slug = text.lower().replace(' ', '-')
                if font == 'Calibri-Bold' and size == 12 and slug in wanted:
                    if slug in blocks:
                        raise ValueError(f'Duplicate SRD entry: {slug}')
                    current = blocks[slug] = []
            elif current is not None:
                current.append(text)
    missing = wanted - blocks.keys()
    if missing:
        raise ValueError(f'Missing SRD entries: {sorted(missing)}')
    return {slug: ' '.join(parts) for slug, parts in blocks.items()}


ATTACK = re.compile(
    r'Melee(?: or Ranged)? Weapon Attack: ([+-]\d+) to hit,'
    r'[^:]+Hit: (\d+)(?: \((\d+)d(\d+)(?: ([+-]) (\d+))?\))? '
    r'(piercing|slashing|bludgeoning) damage'
)


def profile(name, rank, text):
    def field(pattern):
        match = re.search(pattern, text)
        if not match:
            raise ValueError(f'{name}: missing {pattern}')
        return match[1]

    if field(r'Challenge ([\d/]+) ') != RATINGS[rank]:
        raise ValueError(f'{name}: wrong CR in pool')
    scores = re.search(r'STR DEX CON INT WIS CHA (\d+) \([+-]\d+\) (\d+) ', text)
    if not scores:
        raise ValueError(f'{name}: missing ability scores')
    strength, dex = [(int(score) - 10) // 2 for score in scores.groups()]
    parry = field(r'Parry\. .*?adds (\d+) to its AC') if 'Parry.' in text else 0
    turns = MULTI.get(name, (0,))
    if ('Multiattack.' in text) != (len(turns) > 1):
        raise ValueError(f'{name}: check Multiattack selection')
    values = [name, rank, field(r'Armor Class (\d+)'), field(r'Hit Points (\d+)'),
              dex, strength, int('Pack Tactics.' in text), parry, len(turns)]
    attacks = ATTACK.findall(text)
    expected = len(re.findall(r'Melee(?: or Ranged)? Weapon Attack:', text))
    if len(attacks) != expected or max(turns) >= len(attacks):
        raise ValueError(f'{name}: check melee attack format')
    for index in turns:
        bonus, fixed, count, sides, sign, modifier, kind = attacks[index]
        flat = sign + modifier if sign else fixed if not count else 0
        # None of the selected attacks has a separate extra damage die.
        values.extend((bonus, count or 0, sides or 0, flat, 0, int(kind == 'bludgeoning')))
    return ' '.join(map(str, values))


def extract(path):
    data = path.read_bytes()
    if sha256(data).hexdigest() != SRD_SHA256:
        raise ValueError('Expected the SRD 5.1 PDF identified in arena/README.md')
    pool = (HERE / 'pool').read_text().splitlines()
    entries = [(name, rank) for rank, row in enumerate(pool) for name in row.split()]
    names = {name for name, _ in entries}
    if (len(pool) != len(RATINGS) or any(not row.strip() for row in pool)
            or len(names) != len(entries) or len(names) != 62):
        raise ValueError('Expected 62 distinct profiles in the study pool')
    with pymupdf.open(stream=data, filetype='pdf') as doc:
        blocks = stat_blocks(doc, names)
    return ''.join(profile(name, rank, blocks[name]) + '\n' for name, rank in entries)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('--check', action='store_true', help='compare with profiles.txt instead of printing')
    args = parser.parse_args()
    try:
        result = extract(args.pdf)
        if args.check:
            if result != (HERE / 'profiles.txt').read_text():
                parser.error('SRD profiles differ from profiles.txt')
            print('All 62 profiles match SRD 5.1.')
        else:
            sys.stdout.write(result)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
