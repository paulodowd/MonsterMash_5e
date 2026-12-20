from ranks import dc
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "build"
OUT.mkdir(exist_ok=True)
for f,d in zip('RBIS',['lato/Lato_400Regular','lato/Lato_700Bold','lato/Lato_400Regular_Italic','playfair-display/PlayfairDisplay_700Bold']):
 fm.registerFont(TTFont(f,str(ROOT / 'fonts' / (d+'.ttf'))))
fm.registerFontFamily('R',normal='R',bold='B',italic='I')
w,h=105*mm,210*mm*105/148
file='Soul-Card-A5.pdf'
c=Canvas(str(OUT / file),invariant=1,pagesize=(148*mm,210*mm));c.setTitle('Soul Card | Bound and Limbo')
ink='#241F32'; plum='#512752';gold='#DAAE67';paper='#FFFBF1';tint='#EEE5ED'
def fill(k):c.setFillColor(HexColor(k))
def box(x,y,a,b,k):
 fill(k);c.rect(x,h-y-b,a,b,stroke=0,fill=1)
def t(x,y,s,f='R',z=10,k=ink,mid=False):
 fill(k);c.setFont(f,z);(c.drawCentredString if mid else c.drawString)(x,h-y,s)
def line(x,y,X,Y,k=gold,l=.6):
 c.setStrokeColor(HexColor(k));c.setLineWidth(l);c.line(x,h-y,X,h-Y)
def p(y,s,z=10.1,l=12.2,x=17,a=w-34):
 q=Paragraph(s,ParagraphStyle('a',fontName='R',fontSize=z,leading=l,textColor=HexColor(ink)))
 b=q.wrap(a,500)[1];q.drawOn(c,x,h-y-b);return y+b
def head(back=False):
 c.scale(148/105,148/105)
 box(0,0,w,h,paper);box(0,0,w,56,plum if back else ink);line(0,56,w,56,gold,1.3)
 box(14,6,44,44,ink if back else plum)
 for i,j,k,l in [(14,6,58,6),(14,50,58,50),(14,6,14,50),(58,6,58,50)]:line(i,j,k,l)
 if back:
  t(36,25,'d6','S',15,gold,1);t(36,39,'LIMBO','B',7,paper,1)
 else:
  t(36,19,'PR','B',7.5,gold,1);box(19,24,34,21,paper)
 t(69,29,'Soul in Limbo' if back else 'Bound Soul','S',19.5,paper)
 if back:
  t(229,20,'LAST PR','B',7.5,gold);box(228,24,49,19,paper)
 t(70,45,'BINDING    /    SHRINES' if back else 'POSSESSION    /    SOUL BINDING','B',8.5,gold)
 line(16,395,w-16,395)
 t(16,409,'SOUL CARD    /    '+('LIMBO' if back else 'BOUND'),'B',7.4,plum)
 t(w-90,409,'FLIP ON '+('RETURN' if back else 'DEATH'),'B',7.4,plum)
 c.saveState();c.translate(w/2,h-406);c.setLineWidth(.85);c.setStrokeColor(HexColor(plum))
 for j in [1,-1]:c.bezier(-11,0,-4,7*j,4,7*j,11,0)
 fill(plum);c.circle(0,0,3,fill=1,stroke=0);c.restoreState()
def section(y,s):
 t(16,y,s,'S',12.5,plum);line(24+fm.stringWidth(s,'S',12.5),y-4,w-16,y-4)
def body(y,s):return p(y,s,8.25,10.1,16,w-32)
def band(y,s):
 box(15,y,w-30,17,tint);t(w/2,y+11.5,s,'B',8.25,plum,1)
head()
t(16,73,'SOUL NAME','B',7.5,plum);line(70,74,w-16,74)
section(94,'Claim a body')
y=body(100,'Only the killer chooses. Critical kills ruin bodies. Possess, bind or pass before your next turn ends or combat ends, whichever comes first. Death ends unused claims. Nobody inherits them.')

band(137,'Roll 1d20    •    Meet or beat the DC    •    No modifiers')
section(173,'Find your roll')
y=body(179,'Note Possession Rank (PR). Bind with the ally’s last PR. Possess or retry immediately. No action, bonus action or reaction.')

t(16,211,'PR gap = target body’s PR − incoming soul’s PR','B',8.3,plum)
for r,(name,vs) in enumerate([('PR gap',['≤−3','−2','−1','0','+1','+2','+3','+4','+5','+6','+7','≥+8']),('Possess',[dc(i) for i in range(-3,9)]),('Bind',[dc(i,bind=True) for i in range(-3,9)])]):
 yy=217+14*r;box(15,yy,w-30,14,[plum,tint,'#F5EDE3'][r])
 k=paper if not r else ink
 t(19,yy+9.7,name,'B',7.6,k)
 for j,n in enumerate(vs):t(67+j*18.55,yy+9.7,str(n),'B',7.3,k,1)
t(16,270,'Example    PR 5 to PR 7 gives +2. Roll 9+ to possess or 11+ to bind.','I',7.8,plum)
section(287,'Resolve possession')
y=body(294,'<b>Success</b> &nbsp;Enter where it fell. Update PR. Half maximum HP rounded up, full on natural 20. Your old body stays behind. Nobody can possess it or bind a soul to it.')
y=body(y+2,'<b>Failure</b> &nbsp;Keep your body. Natural 1 ruins the corpse. Otherwise you may retry once immediately.')
y=body(y+2,'<b>Desperate possession</b> &nbsp;Lose half current maximum HP rounded up. Survive this cost without reducing it. Same DC. Failure ruins the corpse.')
y=body(y+2,'Keep initiative. No action refresh. Subtract distance moved from new speed (min 0). Finish Multiattack first or lose unused attacks on trying.')
assert y <= 393, y

c.showPage();head(True)
section(70,'The soul tether')
y=body(75,'Record PR. Keep initiative. In Limbo, use the dead body’s Dexterity modifier only for new initiative rolls. On return, use the new body’s stats.')
y=body(y+2,'Set d6 to 6. Lose 1 at the end of each of your combat turns. After claims reset to 6 if above zero. Pause until the next fight. No reset for a brief retreat. Linger stays spent. Telepathy with allies. No touch. Ordinary creatures cannot target you.')
assert y <= 140, y

section(149,'Soul Binding')
band(157,'PR gap = target’s PR − your last PR    •    Use the Bind row')
y=body(180,'Killer gives up claim. Choose Reach before the immediate roll. Binding and Reach take no action, bonus action or reaction.')
y=body(y+2,'<b>Success</b> &nbsp;Enter where it fell. Half maximum HP rounded up, full on natural 20. Keep initiative. Act next normal turn. Killer keeps their body.')
y=body(y+2,'<b>Failure</b> &nbsp;Body spent. With time left, try again on another kill.')

assert y <= 245, y
section(255,'Spend time in Limbo')
y=body(260,'Pay immediately before each roll. No turns pass. Resolve the roll before checking for zero. Repeat Guide or Haunt while affordable. No action, bonus action or reaction.')
for i,(n,v) in enumerate([('Haunt · 1','Enemy attacks with disadvantage (lower of 2d20).'),('Guide · 1','Ally attacks with advantage (higher of 2d20).'),('Reach · 2','Killer rolls Bind with advantage (higher of 2d20).'),('Linger · 0','Once per death on your turn before −1. d20 15+ adds 2 (max 6).')]):
 yy=303+10*i;t(16,yy+7,n,'B',7.6,plum);t(68,yy+7,v,'R',7.6)
section(359,'Return at a shrine')
y=body(363,'At zero, no binding or reset. Volunteer outside combat before draws. Lowest surviving PR minus 2 (min 0) once for all. Step down if needed. Draw separately at random. Full HP.')
assert y <= 394, y
c.showPage();c.save()
