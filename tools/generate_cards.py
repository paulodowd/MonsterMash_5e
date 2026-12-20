"""Build a duplex A5 monster deck offline. Only bundled cards are used by default."""
import argparse
import hashlib
from pathlib import Path
import re
import tempfile

import pymupdf
import yaml
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen.canvas import Canvas

import build_examples as style
from prototypes.ranks import header, possession_rank

ROOT = Path(__file__).resolve().parent
GIANT_RAT = ROOT / 'examples/giant-rat.md'
# Re-review the exact entry and attribution before updating this digest.
REVIEWED = 'c00ee4bf845af08a6e4247385572bb3a556c8cefeb771d28da8af9ec8d1fcd28'
PERSONAL = 'Non-SRD, for personal use only'
SCORES = 'str dex con int wis cha'.split()
CORE = ['name', 'challenge', 'armor_class', 'hit_points', 'speed', *SCORES]
WIDTH = style.W - 34


def parse(text):
    parts = re.split(r'^---[ \t]*$', text, maxsplit=2, flags=re.M)
    if len(parts) != 3 or parts[0].strip():
        raise ValueError('expected YAML front matter between two --- lines')
    # Read scalar text directly so dice, fractions and names keep their spelling.
    node = yaml.compose(parts[1], Loader=yaml.BaseLoader)
    if not isinstance(node, yaml.MappingNode):
        raise ValueError('expected a YAML mapping')
    fields = {}
    for key, value in node.value:
        if not isinstance(key, yaml.ScalarNode) or key.value in fields:
            raise ValueError('expected unique text field names')
        if key.value == 'tags':
            continue
        if not isinstance(value, yaml.ScalarNode) or value.tag.startswith('tag:yaml.org,2002:python'):
            raise ValueError(f'{key.value} must be a scalar')
        fields[key.value] = value.value.strip()
    missing = [key for key in CORE if not fields.get(key)]
    if missing:
        raise ValueError('missing fields: ' + ', '.join(missing))
    match = re.fullmatch(r'(\d+(?:/\d+)?|[⅛¼½])\s*\((\d{1,3}(?:,\d{3})*|\d+)\s*XP\)', fields['challenge'], re.I)
    if not match:
        raise ValueError('expected challenge like 1/8 (25 XP)')
    cr, xp = match.groups()
    if len(cr) > 5 or len(xp) > 10:
        raise ValueError("challenge label too long")
    possession_rank(cr)
    return fields, cr, xp, parts[2].strip()


def wrap(value, font, size, width=WIDTH):
    rows = simpleSplit(value, font, size, width)
    if any(stringWidth(row, font, size) > width for row in rows):
        raise ValueError(f'line too wide: {value[:50]}')
    return rows


def layout(fields, body, srd, offset=0):
    # Coordinates use the same scaled canvas as build_examples.py.
    faces = [[]]
    y = 145 + offset

    def bottom():
        return style.CREDIT_TOP - 12 if srd and len(faces) == 2 else 380

    def block(title, value, *, force_back=False):
        nonlocal y
        rows = [('S', 11, line, 14) for line in wrap(title, 'S', 11)]
        rows += [('R', 8.3, line, 10.5) for line in wrap(value, 'R', 8.3)]
        height = sum(row[3] for row in rows)
        if (force_back and len(faces) == 1) or y + height > bottom():
            faces.append([])
            y = 74
        if len(faces) > 4 or y + height > bottom():
            raise ValueError(f'card overflow in {title or value[:50]}')
        for font, size, line, step in rows:
            faces[-1].append((y, line, font, size))
            y += step
        y += 5

    block('', '  /  '.join(fields[k] for k in ('size', 'type', 'alignment') if fields.get(k)))
    block('', f"AC {fields['armor_class']}   /   HP {fields['hit_points']}   /   Speed {fields['speed']}")
    for key, value in fields.items():
        if key not in CORE + ['layout', 'size', 'type', 'alignment', 'description']:
            block('', f"{key.replace('_', ' ').capitalize()}   {value}")
    # Keep a heading with its first rule even without a blank line.
    body = re.sub(r'^(#{1,6} [^\n]+)\n', r'\1\n\n', body, flags=re.M)
    section = ''
    for paragraph in re.split(r'\n\s*\n|\n(?=#{1,6} |\*\*)', body):
        heading = re.fullmatch(r'#{1,6}\s+([^\n]+)', paragraph)
        if heading:
            if section:
                block(section, '')
            section = heading[1]
            continue
        rule = re.match(r'\*{2,3}([^*]+)\*{2,3}\s*', paragraph)
        title = '  /  '.join(filter(None, [section, rule[1] if rule else '']))
        block(title, paragraph[rule.end():] if rule else paragraph,
              force_back=section.lower() == 'actions')
        section = ''
    if section:
        block(section, '')
    if len(faces) % 2:
        faces.append([])
    return faces


def render(text, path, personal):
    fields, cr, xp, body = parse(text)
    srd = hashlib.sha256(text.encode()).hexdigest() == REVIEWED
    if not personal and not srd:
        raise ValueError('bundled Giant Rat differs from the reviewed SRD example')
    name = fields['name']
    description = fields.get('description') or style.DESCRIPTIONS.get(name, '')
    offset = 12 if description else 0
    faces = layout(fields, body, srd, offset)
    label = 'SRD 5.1' if srd else PERSONAL
    if srd and personal:
        label = 'SRD 5.1, for personal use only'
    c = Canvas(str(path), pagesize=(style.W * style.SCALE, style.H * style.SCALE), invariant=1)
    c.setTitle(f'{name} | {label}')

    def box(x, y, w, h, colour):
        c.setFillColor(HexColor(colour))
        c.rect(x, style.H-y-h, w, h, stroke=0, fill=1)

    def line(x, y, end, bottom):
        c.setStrokeColor(HexColor(style.GOLD))
        c.line(x, style.H-y, end, style.H-bottom)

    def draw(x, y, value, font, size, colour, centre=False):
        c.setFillColor(HexColor(colour))
        c.setFont(font, size)
        (c.drawCentredString if centre else c.drawString)(x, style.H-y, value)

    ids = ['1A', '1B', '2A', '2B'][:len(faces)]
    for i, rows in enumerate(faces):
        c.scale(style.SCALE, style.SCALE)
        box(0, 0, style.W, style.H, style.PAPER)
        box(0, 0, style.W, 56, style.INK if i < 2 else style.PLUM)
        subtitle = ids[i] + ('    /    SRD 5.1' if srd else '')
        header(cr, name, subtitle, box=box, line=line, t=draw,
               width=style.W, ink=style.INK, plum=style.PLUM, gold=style.GOLD, paper=style.PAPER)
        line(0, 56, style.W, 56)
        if i == 0:
            if description:
                style.description(draw, description)
            box(17, 68 + offset, WIDTH, 54, style.TINT)
            for j, key in enumerate(SCORES):
                x = 17 + (j + .5) * WIDTH / 6
                score = re.fullmatch(r'(\d{1,2})(?:\s*\(([+−-]?\d{1,2})\))?', fields[key])
                if not score:
                    raise ValueError(f'invalid ability score: {key}')
                modifier = score[2] or f'{(int(score[1])-10)//2:+d}'
                draw(x, 81 + offset, key.upper(), 'B', 8, style.PLUM, True)
                draw(x, 99 + offset, score[1], 'B', 13, style.INK, True)
                draw(x, 114 + offset, modifier, 'R', 9, style.PLUM, True)
        for y, value, font, size in rows:
            draw(17, y, value, font, size, style.PLUM if font == 'S' else style.INK)
        notes = rows[-1][0] + 26 if rows else 80
        limit = 383
        if srd and i == 1:
            style.attribution(draw)
            limit = style.CREDIT_TOP - 12
        if notes < limit - 33:
            draw(17, notes, 'Notes', 'S', 11, style.PLUM)
            for top in range(int(notes)+18, limit, 18):
                line(17, top, style.W-17, top)
        line(17, 393, style.W-17, 393)
        link = 'Next ' + ids[i+1] if i+1 < len(ids) else 'Return to 1A'
        draw(17, 408, f'{xp} XP    /    {link}', 'B', 8, style.PLUM)
        if personal:
            c.setFont('R', style.NOTICE_SIZE)
        c.drawRightString(style.W-17, style.H-408, label)
        c.showPage()
    c.save()


def generate(inputs, out):
    personal = bool(inputs)
    if out.is_symlink():
        raise ValueError('choose a new output directory, not a symbolic link')
    out = out.resolve()
    if personal and out.is_relative_to(ROOT.parent):
        raise ValueError('choose an output directory outside the public repository')
    if out.exists():
        raise ValueError(f'choose a new output directory: {out} already exists')
    style.register_fonts()
    out.parent.mkdir(parents=True, exist_ok=True)
    # Publish the directory only after every face has rendered successfully.
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        work = Path(tmp) / 'cards'
        work.mkdir()
        if not personal:
            for card in style.CARDS:
                style.render(**card, output=work)
            inputs = [GIANT_RAT]
        for index, src in enumerate(inputs, 1):
            text = src.read_text(encoding='utf-8-sig')
            filename = f'{index:03d}-{src.stem}-A5.pdf' if personal else 'Giant-Rat-A5.pdf'
            try:
                render(text, work / filename, personal)
            except (ValueError, yaml.YAMLError) as error:
                raise ValueError(f'{src}: {error}') from error
        with pymupdf.open() as deck:
            for path in sorted(work.glob('*.pdf')):
                with pymupdf.open(path) as card:
                    deck.insert_pdf(card)
            deck.save(work / ('Personal-use-only.pdf' if personal else 'SRD-5.1.pdf'))
        work.rename(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument('--personal-use-only', nargs='+', type=Path, metavar='FILE',
                        help='use your own local Markdown, including non-SRD content, for personal use only')
    parser.add_argument('--out', type=Path, help='new directory (default: build/srd-cards)')
    args = parser.parse_args()
    if args.personal_use_only and not args.out:
        parser.error('--personal-use-only requires --out outside the public repository')
    out = args.out or style.OUT / 'srd-cards'
    try:
        generate(args.personal_use_only, out)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"{'Personal use only' if args.personal_use_only else 'SRD 5.1'}: {out}")


if __name__ == '__main__':
    main()
