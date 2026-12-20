"""Choose three prompts using the same data and die order as GM cards 4–6."""
from pathlib import Path
import argparse, json, random

TABLES = json.loads(Path(__file__).with_name('noncombat.json').read_text())
def scene(rolls):
    if len(rolls)!=3:
        raise ValueError('Supply obstacle, complication and objective in order.')
    for (name, rows), roll in zip(TABLES.items(), rolls):
        if not 1 <= roll <= len(rows):
            raise ValueError(f'{name} needs a value from 1 to {len(rows)}')
        yield f'{name.title()} [{roll}]  ' + '  /  '.join(rows[roll-1])

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rolls', type=int, nargs='*',help='optional d12 d12 d8 results')
    parser.add_argument('--seed',type=int)
    args=parser.parse_args()
    rng=random.Random(args.seed)
    try:
        print('\n'.join(scene(args.rolls or [rng.randint(1,len(v)) for v in TABLES.values()])))
    except ValueError as exc:
        parser.error(str(exc))
