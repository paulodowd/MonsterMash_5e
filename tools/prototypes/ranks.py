"""Shared campaign defaults for card production and play."""
from fractions import Fraction

def possession_rank(cr):
    label = str(cr).strip().split()[0] if str(cr).strip() else ''
    label = {'⅛': '1/8', '¼': '1/4', '½': '1/2'}.get(label, label)
    try:
        value = Fraction(label)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f'Invalid challenge rating {cr!r}') from error
    ladder = (0, Fraction(1,8), Fraction(1,4), Fraction(1,2))
    if value in ladder:
        return ladder.index(value)
    if value.denominator == 1 and value > 0:
        return int(value) + 3
    raise ValueError(f'Unsupported challenge rating {cr!r}')

def dc(gap, *, bind=False):
    return max(2, min(20, (7 if bind else 5) + 2 * gap))

def header(cr, title, subtitle, *, box, line, t, width, ink, plum, gold, paper):
    """Side-by-side CR and PR badges on every main and supplemental face."""
    from reportlab.pdfbase.pdfmetrics import stringWidth
    box(13, 0, 34, 50, plum)
    box(47, 0, 34, 50, gold)
    for x in (13,47,81):
        line(x,0,x,50)
    line(13,50,81,50)
    for x,label,value,colour in [(30,'CR',str(cr),paper),(64,'PR',str(possession_rank(cr)),ink)]:
        t(x,17,label,'B',9,gold if label=='CR' else ink,1)
        size = min(21, 29/stringWidth(value,'B',1))
        t(x,40,value,'B',size,colour,1)
    for y,s,font,limit,col in [(29,title,'S',19.5,paper),(45,subtitle,'B',8.6,gold)]:
        z = min(limit,(width-104)/stringWidth(s,font,1))
        if z < 7.1:
            raise ValueError(f'Header needs a shorter label or a line break: {s}')
        t(92,y,s,font,z,col)
