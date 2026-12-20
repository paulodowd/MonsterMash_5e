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
file='GM-Cards-A5.pdf'
c=Canvas(str(OUT / file),invariant=1,pagesize=(148*mm,210*mm));c.setTitle('GM Cards | Possession campaign')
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
CR=['0','1/8','1/4','1/2']+[str(i) for i in range(1,31)]
XP=[10,25,50,100,200,450,700,1100,1800,2300,2900,3900,5000,5900,7200,8400,10000,11500,13000,15000,18000,20000,22000,25000,33000,41000,50000,62000,75000,90000,105000,120000,135000,155000]
def row(i):
    def pick(percent):
        return CR[min(range(min(i+3,len(CR))),key=lambda j:abs(XP[j]*100-XP[i]*4*percent))]
    return [pick(k) for k in (65,31,19,13)]+[pick(36)+' + '+pick(11),pick(24)+' + '+pick(9)]
def header(code,title,sub):
 global theme,card
 card=code
 theme={'1':ink,'2':plum,'3':'#204846'}[code[0]]
 c.scale(148/105,148/105)
 box(0,0,w,h,paper);box(0,0,w,48,theme)
 box(14,0,36,43,gold)
 t(32,15,'GM','B',8,ink,1);t(32,35,code,'B',17,ink,1)
 t(61,25,title,'S',17.5,paper);t(62,39,sub,'B',7.6,gold)
 line(0,48,w,48,gold,1.3)
def foot(s):
 line(15,395,w-15,395)
 t(15,409,'GM   /   '+card,'B',7.6,theme)
 t(w-15-fm.stringWidth(s,'B',7.5),409,s,'B',7.5,theme)
 c.showPage()
def section(y,s):
 t(15,y,s,'S',12.5,theme);line(23+fm.stringWidth(s,'S',12.5),y-4,w-15,y-4)
def body(y,s):return p(y,s,8.25,10.1,15,w-30)
def band(y,s):
 assert fm.stringWidth(s,'B',7.8)<w-36,s
 box(15,y,w-30,17,theme);t(w/2,y+11.4,s,'B',7.8,paper,1)
def table(y,widths,rows,z=7.85,pad=3.0):
 widths=widths+[w-30-sum(widths)]
 for i,values in enumerate(rows):
  parts=[]
  for j,(a,s) in enumerate(zip(widths,values)):
   f='B' if i==0 or j==0 else 'R'
   q=Paragraph(s,ParagraphStyle('r',fontName=f,fontSize=z,leading=z+1.6,textColor=HexColor(paper if not i else theme if j==0 else ink)))
   parts.append((q,q.wrap(a-7,300)[1]))
  ht=max(hh for q,hh in parts)+pad*2
  box(15,y,w-30,ht,theme if not i else ('#E4EEEA' if card[0]=='3' else tint) if i%2 else paper)
  x=15
  for (q,hh),a in zip(parts,widths):
   q.drawOn(c,x+3.5,h-y-(ht+hh)/2);x+=a
  y+=ht
 return y
def check(y):
 print(card,round(y,1))
 assert y<393
header('1A','Choose the encounter','FOUR PLAYERS    /    OPTIONAL d12 TABLE')
section(67,'Find the party CR')
y=body(73,'Add <b>XP</b> for occupied bodies only. Count a fighting CR 0 as 10 XP. Up to 70 XP use party CR 0 (routine column on <b>2A</b>). Otherwise use the nearest total on <b>2B</b>. Round ties down.')
y=body(y+4,'One <b>step</b> moves one place on this CR ladder. Cap at 0 and 30.')
band(y+5,'0    /    1/8    /    1/4    /    1/2    /    1    /    2    /    3    /    …    /    30')
section(y+40,'Choose a purpose or roll 1d12')
y=table(y+47,[27,62],[
('d12','Purpose','Enemies to draw'),
('1–2','Hunt','One useful body one step above party CR.'),
('3–7','Routine','Roll on <b>2A</b>. Use the CR table on <b>2B</b>.'),
('8–9','Challenge','Three enemies at party CR.'),
('10','Danger','Two at party CR plus one a step higher.'),
('11','Mortal','Four at party CR. Allow retreat.'),
('12','Recovery','Offer a rescue or a useful body on <b>3B</b>.')])
section(y+18,'Before rolling initiative')
y=body(y+24,'Check reach, damage and area attacks. Offer cover and an exit. Warn of greater dangers in advance. Recovery on <b>3B</b> is optional.')
y=body(y+4,'<b>Routine.</b> If at least two bodies have half maximum HP or less, use the next lower party CR row if available.')
y=body(y+6,'<b>Historical melee simulation.</b> Individual initiative, no binding. Both sides targeted low HP. Four CR 1 players won 88% against three CR 1 foes and 49% against four.')
check(y);foot('1B   OBJECTIVES     /     2A   ROUTINE     /     3A   TACTICS')
header('1B','Give the fight a purpose','ROLL SEPARATELY    /    OPTIONAL GM RULES')
section(67,'What will end the fight?')
y=table(74,[26,64],[
('d6','Objective','Resolution'),
('1','Break through','Cross the gate. The sentries stay at their post.'),
('2','Steal the relic','Get the relic off the map. The carrier leaves a visible trail.'),
('3','Hold the ground','Keep one ally on the seal for three consecutive rounds to open the vault.'),
('4','Hunt a body','Name a needed trait. On round three its owner tries to escape.'),
('5','Protect a guide','Escort the guide to the far edge. Enemies try to block the route.'),
('6','Stop the alarm','Reach the bell before the runner does. If it rings, the next patrol is alert.')])
section(y+18,'Which body changes the odds?')
y=table(y+25,[26,84],[
('d6','Obstacle','A way through'),
('1','A narrow drain','A Tiny scout releases the latch.'),
('2','A collapsed bridge','A flier carries a line across.'),
('3','A flooded passage','A swimmer opens a sluice.'),
('4','A sheer shaft','A climber lowers the lift.'),
('5','A buried cache','A burrower finds the tunnel.'),
('6','A lightless hall','A creature with blindsight scouts ahead.')],7.65,2.4)
y=body(y+8,'<b>Leave a second route.</b> A failed roll or a critical kill can ruin the useful body. Offer a slower, noisier or more costly alternative.')
check(y);foot('1A   ENCOUNTER CHOICE     /     3A   ENEMY BEHAVIOUR')
header('2A','Routine encounter','ROLL 1d20    /    DRAW BY CHALLENGE RATING')
section(67,'Roll for the formation')
y=body(74,'For party CR 0, use the <b>last column only</b>. Otherwise find your party row on <b>2B</b> and read the column named by your roll.')
y=table(y+7,[35,56,110],[
('d20','Formation','How to read 2B','CR 0 party'),
('1–3','Solo','One enemy','1 × CR 1/8'),
('4–7','Pair','Two at listed CR','2 × CR 0'),
('8–10','Trio','Three at listed CR','3 × CR 0'),
('11–13','Pack','Four at listed CR','2 × CR 0'),
('14–17','Escort','Leader + two guards','3 × CR 0'),
('18–20','Band','Leader + three guards','1 × CR 1/8<br/>and 1 × CR 0')],7.8,3.7)
section(y+18,'Draw from the local pool')
y=body(y+24,'Cap enemies at occupied bodies. Drop guards first. In mixed groups read leader CR then each guard’s CR. Shuffle by CR. Draw per enemy. Track duplicate HP separately. For gaps step down until eligible, reroll or choose an alternative.')
y=body(y+4,'<b>Last Survivor.</b> One enemy at most. For a lone CR 0 body skip the roll. Choose a CR 0 foe. Compare HP, AC, attack bonuses and damage. Show an exit and a way to avoid combat.')
section(y+18,'Worked example')
y=body(y+24,'CR 1, 2, 3 and 4 total 2,450 XP. Use 2,800 XP (row 3).')
y=body(y+4,'15 gives Escort. <b>4 + 1</b> gives a CR 4 leader and two CR 1 guards.')
check(y);foot('2B   ENEMY CR TABLE     /     1A   PARTY CR')
card='2B';theme=plum
c.scale(148/105,148/105)
box(0,0,w,h,paper);box(0,0,w,35,plum)
t(14,22,'Routine CRs','S',14,paper)
t(113,14,'ESCORT     1 leader + 2 guards','B',7.7,gold)
t(113,26,'BAND         1 leader + 3 guards','B',7.7,gold)
cols=[34,65,93,119,146,172,211,260]
for i in range(34):
 yy=40+i*9.4
 vals=['Party XP','CR','Solo','Pair','Trio','Pack','Escort','Band'] if i==0 else [f'{XP[i]*4:,}',CR[i]]+row(i)
 box(13,yy,w-26,9.4,ink if not i else tint if i%2 else paper)
 if i:box(13,yy,66,9.4,'#EAD7B8' if i%2 else '#F6EBD6')
 for j,(x,s) in enumerate(zip(cols,vals)):t(x,yy+7,s,'B' if not i or j<2 else 'R',7.3,paper if not i else ink,1)
for x in [79,185,236]:line(x,40,x,40+34*9.4,gold,.4)
check(p(364,'<b>70 XP or less</b> &nbsp;See 2A for CR 0. Gold columns show party values. Read enemy CRs across. Party CR 6–30 is untested.',7.6,9.2,15,w-30))
foot('2A   ROLL FOR FORMATION     /     3A   TACTICS')
header('3A','Enemy behaviour','CHOOSE BY INT OR ROLL 1d6    /    OPTIONAL GM RULES')
section(67,'Who gets attacked?')
y=body(73,'Choose a style before initiative. Use the leader’s INT or roll once per group. Break ties randomly. Retarget if a foe falls.')
y=table(y+6,[25,37,62],[
 ('d6','INT','Style','At the start of each turn'),
 ('1','1–3','Nearest','Close on the nearest foe.'),
 ('2','4–6','Random','Roll among reachable foes.'),
 ('3','7–9','Retaliate','Attack the last creature to hurt you. Otherwise take the nearest.'),
 ('4','10–12','Wounded','Choose the lowest current HP.'),
 ('5','13–15','Coordinate','The leader marks an exposed foe. Allies focus on it while able.'),
 ('6','16+','Exploit','Use a weakness you have seen. Block cover or cut off escape.')],7.8,2.8)
section(y+18,'When do they break?')
y=body(y+24,'Roll once when half fall or the leader drops. For a lone foe, roll when it first drops to half its maximum HP or less. A parent may defend its young regardless.')
y=table(y+5,[34,65],[
 ('d6','Response','Next move'),
 ('1–2','Flee','Disengage towards safety.'),
 ('3–4','Bargain','Offer a route, truce or information.'),
 ('5–6','Hold','Defend the objective until the next turn.')],7.7,2.9)
y=body(y+6,'<b>Historical melee simulation.</b> Individual initiative, no binding. Four CR 1 players focused fire. Body loss in routine fights was 19% against random targeting and 64% against lowest HP.')
check(y);foot('3B   RESCUE & SHRINES     /     1B   OBJECTIVES')
header('3B','Rescue & return','THE SOUL TETHER    /    LIMBO')
section(67,'At 0 HP after survival traits')
y=body(74,'Melee knockout? Stable, unconscious, still bound. Otherwise die without saves. Note last PR. Keep initiative. Set d6 to 6. Lose 1 at the end of each of your combat turns.')
y=body(y+4,'<b>GM ends combat.</b> Finish attacks and effects. Resolve claims or pass, then reset to 6 if above zero. Pause until the next fight. No reset for a brief retreat. Linger stays spent.')
section(y+18,'Offer a recovery encounter')
y=body(y+24,'Optional. One reachable foe up to last PR (lowest party PR if none in Limbo).')
y=table(y+6,[24,72],[
 ('d6','Opportunity','What the players see'),
 ('1–2','Scavenger','A scavenger feeds on a fallen body.'),
 ('3–4','Disturbed nest','A small creature darts towards a crack.'),
 ('5','Straggler','A wounded sentry limps away.'),
 ('6','Useful visitor','A climber or flier crosses the route.')],7.7,3)
section(y+18,'Resolve the killing blow')
y=body(y+24,'Critical kills ruin bodies. The killer may bind one soul using its last PR. Binding and Reach take no action, bonus action or reaction.')
y=body(y+4,'<b>Reach.</b> Soul subtracts 2 from its d6 now for advantage. Killer rolls Bind immediately. Check zero after the roll. Half HP rounded up, full on natural 20. Failure spends the body.')
section(y+18,'At zero, wait for a shrine')
y=body(y+24,'Outside combat take volunteers first. Lowest surviving PR minus 2 (min 0) once for all. Step down if needed. Draw independently at random. Full HP.')
check(y);foot('SOUL CARD   BIND TABLE & LIMBO POWERS')
c.save()
