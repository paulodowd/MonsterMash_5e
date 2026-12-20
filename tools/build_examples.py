"""Render the three SRD 5.1 examples to build/ for review before copying."""
from pathlib import Path
import json

from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit

from prototypes.ranks import header

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'build'
INK, PLUM, GOLD, PAPER, TINT = '#241F32', '#512752', '#DAAE67', '#FFFBF1', '#EEE5ED'
SCALE = 148 / 105
W, H = 105 * mm, 210 * mm / SCALE
# Both card renderers scale their canvas. Keep notices at 8 physical points.
NOTICE_SIZE = 8 / SCALE
CREDIT_TOP = 351
SOURCE = 'https://media.dndbeyond.com/compendium-images/srd/5.1/SRD_CC_v5.1.pdf'
MODIFICATION = 'Reformatted for Monster Mash, with original creature descriptions and Possession Ranks added.'
UNRATED_MODIFICATION = 'Reformatted for Monster Mash, with an original creature description added.'
CREDIT = (
    'This work includes material taken from the System Reference Document 5.1 '
    '(“SRD 5.1”) by Wizards of the Coast LLC and available at '
    'https://dnd.wizards.com/resources/systems-reference-document. The SRD 5.1 '
    'is licensed under the Creative Commons Attribution 4.0 International License '
    'available at https://creativecommons.org/licenses/by/4.0/legalcode.'
)

SMELL = ('Keen Smell', 'Roll Wisdom (Perception) checks with advantage when you rely on smell.')
CARDS = [
    dict(name='Rat', size='Tiny', page=387, cr='0', xp=10, ac=10, natural=False, hp='1 (1d4 − 1)',
         speed='20 ft.', scores=[2, 11, 9, 2, 10, 4], senses='Darkvision 30 ft.  /  Passive Perception 10',
         traits=[SMELL], actions=[('Bite', '+0 to hit', '1 piercing damage.')]),
    dict(name='Wolf', size='Medium', page=393, cr='1/4', xp=50, ac=13, natural=True, hp='11 (2d8 + 2)',
         speed='40 ft.', scores=[12, 15, 12, 3, 12, 6], senses='Passive Perception 13',
         skills='Perception +3, Stealth +4',
         traits=[('Keen Hearing and Smell', 'Roll Wisdom (Perception) checks with advantage when you rely on hearing or smell.'),
                 ('Pack Tactics', 'You have advantage on attacks against a creature while at least one of your allies is within 5 ft. of it and that ally is not incapacitated.')],
         actions=[('Bite', '+4 to hit', '7 (2d4 + 2) piercing damage. A creature hit must make a DC 11 Strength saving throw. On a failure, it falls prone.')]),
    dict(name='Brown Bear', size='Large', page=369, cr='1', xp=200, ac=11, natural=True, hp='34 (4d10 + 12)',
         speed='40 ft.', climb='30 ft.', multiattack=True, scores=[19, 10, 16, 2, 13, 7], senses='Passive Perception 13',
         skills='Perception +3', traits=[SMELL],
         actions=[('Bite', '+5 to hit', '8 (1d8 + 4) piercing damage.'),
                  ('Claws', '+5 to hit', '11 (2d6 + 4) slashing damage.')]),
]


# Original flavour text, separate from the source rules and stat blocks.
DESCRIPTIONS = json.loads((ROOT / 'descriptions.json').read_text(encoding='utf-8'))


def description(draw, value):
    """One centred italic line on the first face, in physical points."""
    width = pdfmetrics.stringWidth(value, 'I', 1)
    size = min(11 / SCALE, (W - 34) / max(width, 1))
    if size * SCALE < 10 or '\n' in value:
        raise ValueError('description must fit one line at 10 pt or larger')
    draw(W/2, 69, value, 'I', size, PLUM, True)


def attribution(draw, *, ranked=True):
    rows = simpleSplit(CREDIT, 'R', NOTICE_SIZE, W-34)
    note = MODIFICATION if ranked else UNRATED_MODIFICATION
    rows.extend(simpleSplit(note, 'R', NOTICE_SIZE, W-34))
    if CREDIT_TOP + len(rows) * 10 / SCALE > 387:
        raise ValueError('Attribution overflow')
    draw(17, CREDIT_TOP, 'Attribution:', 'B', NOTICE_SIZE, PLUM)
    for i, row in enumerate(rows, 1):
        draw(17, CREDIT_TOP + i * 10 / SCALE, row, 'R', NOTICE_SIZE, INK)


def render(name, size, page, cr, xp, ac, natural, hp, speed, scores, senses, traits, actions,
           skills=None, climb=None, multiattack=False, output=OUT):
    path = output / (name.replace(' ', '-') + '-A5.pdf')
    c = Canvas(str(path), pagesize=(148 * mm, 210 * mm), invariant=1)
    c.setTitle(f'{name} | Monster Mash | SRD 5.1')

    def box(x, y, w, h, colour):
        c.setFillColor(HexColor(colour))
        c.rect(x, H-y-h, w, h, stroke=0, fill=1)

    def line(x, y, end, bottom):
        c.setStrokeColor(HexColor(GOLD))
        c.setLineWidth(.7)
        c.line(x, H-y, end, H-bottom)

    def text(x, y, value, font='R', pt=9, colour=INK, centre=False):
        c.setFillColor(HexColor(colour))
        c.setFont(font, pt)
        (c.drawCentredString if centre else c.drawString)(x, H-y, str(value))

    def paragraph(y, value, pt=9, colour=INK):
        for row in simpleSplit(value, 'R', pt, W-34):
            text(17, y, row, 'R', pt, colour)
            y += pt * 1.25
        return y

    def face(side, label, link):
        c.scale(SCALE, SCALE)
        box(0, 0, W, H, PAPER)
        box(0, 0, W, 56, INK)
        header(cr, name, side + '    /    ' + label.upper(), box=box, line=line, t=text,
               width=W, ink=INK, plum=PLUM, gold=GOLD, paper=PAPER)
        line(0, 56, W, 56)
        line(17, 393, W-17, 393)
        text(17, 408, f'SRD 5.1   /   p. {page}', 'B', 8, PLUM)
        c.linkURL(f'{SOURCE}#page={page}', (17, H-412, 94, H-395), relative=1)
        text(W/2, 408, link, 'B', 8, PLUM, True)
        text(W-39, 408, f'{xp} XP', 'B', 8, PLUM, True)

    face('1A', size + ' beast   /   unaligned', '1B   ACTIONS   ›')
    description(text, DESCRIPTIONS[name])
    c.saveState()
    c.translate(0, -11)
    for i, (label, value) in enumerate([('ARMOUR CLASS', ac), ('HIT POINTS', hp), ('SPEED', speed)]):
        x = 57 + i * 91
        text(x, 78, label, 'B', 8, PLUM, True)
        text(x, 96, value, 'B', 12, INK, True)
    box(17, 109, W-34, 47, TINT)
    for i, (key, value) in enumerate(zip('STR DEX CON INT WIS CHA'.split(), scores)):
        x = 17 + (i+.5)*(W-34)/6
        text(x, 121, key, 'B', 8, PLUM, True)
        text(x, 137, value, 'B', 13, INK, True)
        text(x, 150, f'{(value-10)//2:+d}', 'R', 9, PLUM, True)
    y = 172
    for label, value in [('Armour', 'Natural armour' if natural else None),
                         ('Climb', climb), ('Skills', skills), ('Senses', senses), ('Languages', '—')]:
        if value:
            text(17, y, label, 'B', 9, PLUM)
            text(75, y, value)
            y += 14
    line(17, y, W-17, y)
    for title, body in traits:
        text(17, y+20, title, 'S', 13, PLUM)
        y = paragraph(y+34, body) + 1
    c.restoreState()
    if y + 11 > 363:
        raise ValueError(f'{name} traits overflow')
    text(17, 377, 'CURRENT HP', 'B', 8, PLUM)
    line(77, 378, 149, 378)
    text(170, 377, 'TEMPORARY HP', 'B', 8, PLUM)
    line(242, 378, W-17, 378)
    c.showPage()

    face('1B', 'Actions   /   notes', '‹   1A   TRAITS')
    y = 82
    if multiattack:
        text(17, y, 'Multiattack', 'S', 13, PLUM)
        y = paragraph(y+16, 'Make one Bite attack and one Claws attack.') + 14
    for title, bonus, damage in actions:
        text(17, y, title, 'S', 13, PLUM)
        box(17, y+8, W-34, 21, TINT)
        text(W/2, y+22, f'Melee weapon   /   {bonus}   /   5 ft. reach   /   one target', 'B', 8.5, PLUM, True)
        y = paragraph(y+44, 'Hit   ' + damage) + 14
    text(17, y, 'Notes', 'S', 13, PLUM)
    if y > 305:
        raise ValueError(f'{name} actions overflow')
    for rule in range(round(y)+18, CREDIT_TOP-12, 18):
        line(17, rule, W-17, rule)
    attribution(text)
    c.showPage()
    c.save()


def register_fonts():
    for key, font in [('R', 'lato/Lato_400Regular'), ('B', 'lato/Lato_700Bold'),
                      ('I', 'lato/Lato_400Regular_Italic'), ('S', 'playfair-display/PlayfairDisplay_700Bold')]:
        pdfmetrics.registerFont(TTFont(key, str(ROOT / 'fonts' / (font + '.ttf'))))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    register_fonts()
    for card in CARDS:
        render(**card)
