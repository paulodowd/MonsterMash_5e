"""Rank local Markdown entries by approximate body length. No network or YAML parser."""
import argparse
import csv
from pathlib import Path
import re
import sys


def inspect(path):
    text = path.read_text(encoding='utf-8-sig')
    parts = re.split(r'^---[ \t]*$', text, maxsplit=2, flags=re.M)
    if len(parts) == 3 and not parts[0].strip():
        body, status = parts[2], 'delimited'
    else:
        body, status = text, 'check-header'
    words = len(re.findall(r"[\w]+(?:['’+-][\w]+)*", body))
    return words, status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path, help='path to _creatures or examples')
    args = parser.parse_args()
    files = sorted(p for p in args.folder.rglob('*') if p.suffix.lower() in {'.md', '.markdown'} and p.is_file())
    if not files:
        parser.error('No Markdown files in ' + str(args.folder))
    rows = []
    for path in files:
        try:
            count, status = inspect(path)
        except (UnicodeError, OSError) as exc:
            print(path, exc, file=sys.stderr)
            count, status = -1, 'unreadable'
        rows.append((count, status, path.relative_to(args.folder).as_posix()))
    writer = csv.writer(sys.stdout)
    writer.writerow(['body_words_approx', 'front_matter', 'file'])
    writer.writerows(sorted(rows, key=lambda row: (-row[0], row[2])))


if __name__ == '__main__':
    main()
