"""Isolate experimental output from the checked-in baseline."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'arena'
FILES = ('cells.csv', 'summary.csv', 'Encounter-Results.md')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='10,000 fights per cell, compare baseline bytes')
    args = parser.parse_args()
    count = 10000 if args.full else 100
    out = ROOT / 'build' / ('full' if args.full else 'smoke')
    out.mkdir(parents=True, exist_ok=True)
    import os
    if not shutil.which('g++'):
        parser.error('g++ required. On Kubuntu install g++ with apt.')
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        for name in ('run.py','report.py','battle.cpp','profiles.txt'):
            shutil.copyfile(SRC/name, Path(tmp)/name)
        for name in ('run.py','report.py'):
            subprocess.run([sys.executable, name], cwd=tmp, env=dict(os.environ, N=str(count)), check=True)
        for name in FILES:
            shutil.copyfile(Path(tmp)/name, out/name)
    print('Results:', out)
    if args.full:
        changed = [name for name in FILES if (out/name).read_bytes() != (SRC/'srd'/name).read_bytes()]
        if changed:
            raise SystemExit('Baseline differs: '+', '.join(changed)+'. Check compiler, RNG, line endings and source changes.')
        print('All three saved outputs reproduced byte for byte.')

if __name__ == '__main__':
    main()
