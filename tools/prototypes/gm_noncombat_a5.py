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
file='GM-Noncombat-A5.pdf'
c=Canvas(str(OUT / file),invariant=1,pagesize=(148*mm,210*mm));c.setTitle('Non-combat encounters | GM cards 4–6')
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
def header(code,title,sub):
 global theme,card
 card=code
 theme={'4':ink,'5':plum,'6':'#204846'}[code[0]]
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
  box(15,y,w-30,ht,theme if not i else ('#E4EEEA' if card[0]=='6' else tint) if i%2 else paper)
  x=15
  for (q,hh),a in zip(parts,widths):
   q.drawOn(c,x+3.5,h-y-(ht+hh)/2);x+=a
  y+=ht
 return y
def check(y):
 print(card,round(y,1))
 assert y<393
import json
data=json.loads((ROOT/'noncombat.json').read_text())
def rolltable(key,columns,titles,y):
 rows=data[key]
 return table(y,columns,[('d'+str(len(rows)),*titles)]+[(str(i),a,b) for i,(a,b) in enumerate(rows,1)],7.75,2.7)
def note(y,title,text):
 section(y+18,title)
 return body(y+24,text)
def scenes(code,title,sub,items,footer):
 header(code,title,sub)
 y=54
 for name,clue,catch,ideas in items:
  section(y+14,name)
  y=body(y+21,clue)
  y=body(y+4,'<b>Catch.</b> '+catch)
  y=body(y+4,'<b>Possible approaches.</b> '+ideas)+6
 band(367,{'4B':'Ask who goes last and what they leave behind.','5B':'Ask what the other side needs before asking for a roll.','6B':'Give private clues freely when a sense applies.'}[code])
 check(y);foot(footer)

header('4A','The obstacle','NON-COMBAT    /    ROLL 1d12')
band(58,'4A   Obstacle d12     /     5A   Complication d12     /     6A   Objective d8')
y=rolltable('obstacle',[25,94],('What blocks them?','What can they observe?'),82)
y=note(y,'Give the players something to test','Describe the clue first. Decide how the obstacle reacts to pressure, sound, heat or movement. Let a small experiment reveal one reliable fact before anyone risks a body.')
y=note(y,'Look at their monster cards','Pick a detail you rarely use. Could a creature’s size, scent, diet, movement or senses change what the party can do? Let a player surprise you with a different approach.')
check(y);foot('4B   PHYSICAL PUZZLES     /     5A   ADD A COMPLICATION')
scenes('4B','Physical puzzles','SIZE    /    WEIGHT    /    BREATH',[
 ('The Gate of a Thousand Holes',
 'A breeze whistles through finger-wide holes. One hole goes quiet each time a latch clicks behind the stone.',
 'Someone must hold the inner lever down until the last traveller crosses. The door then drops.',
 'Follow the silent hole with a hooked wire. Send mist through to scout. Jam the lever with a wedge of ice that melts after the crossing.'),
 ('The Bridge That Remembers',
 'A loose stone lands on the bridge. Its slab sinks a finger’s width and stays there. Deep grooves run under the handrail.',
 'Each load pushes a slab lower. The party must bring a cart back across the same bridge.',
 'A climber could sling a rope beneath the span. Haul heavy bodies across on the rail or spread the cart’s weight over planks.'),
 ('The Drowned Library',
 'An archivist needs a treaty. Bubbles escape from a ceiling vent above the sealed cabinets. A loose page turns to pulp.',
 'A swimmer can read the brass labels. Opening the right cabinet underwater will destroy the treaty.',
 'Divert air under an upturned boat. Lift the sealed cabinet with floats or trace the vent to a drain.')],
 '4A   OBSTACLES     /     5A   COMPLICATIONS')
header('5A','The complication','NON-COMBAT    /    ROLL 1d12')
y=body(59,'Add one constraint. Tell the players what is at risk before they commit. If a roll repeats the obstacle, change who is affected.')
y=rolltable('complication',[24,139],('What makes it harder?','Ask the players'),y+8)
y=note(y,'Set the cost of failure','Choose a cost the players can see coming. A broken seal lets water in, a witness reports them or the next crossing takes longer. Leave another approach open.')
y=note(y,'Protect the choice','If a rare trait would solve everything, let it work. If no one has it, offer a route using tools, timing or a bargain.')
check(y);foot('5B   SOCIAL DILEMMAS     /     6A   SET THE OBJECTIVE')
scenes('5B','Social dilemmas','TRUST    /    TRADE    /    CONSENT',[
 ('The Court of the Blind King',
 'The guards wave two strangers through after sniffing their wrists. A scented bowl stands beside a worn drum.',
 'The king admits kin. A borrowed body carries the right scent but knows nothing of the greeting.',
 'Watch a family enter. Copy the rhythm with a tail, ask a courtier for sponsorship or offer a service in exchange for guest rights.'),
 ('The Monster Market',
 'A ferryman wants a light that works underwater. Nearby traders spin webbing, polish shells and barter in favours.',
 'No one takes coins. The glowing beetles will work only if they can get home before dawn.',
 'Trade silk for a clear shell and arrange a return trip. A luminous swimmer could also guide the boat directly.'),
 ('The Shepherd’s Dilemma',
 'Only the tiny valley folk can reach the dam’s release pin. Their shepherd offers tea as the flood bell rings.',
 'The shepherd fears that opening the sluice will drown the flock. The party needs the lower road drained.',
 'Move the flock first. Give a volunteer a signal line. Snare the pin with a loop of fine silk.')],
 '5A   COMPLICATIONS     /     6A   OBJECTIVES')
header('6A','The objective','NON-COMBAT    /    ROLL 1d8')
y=rolltable('objective',[25,98],('What do they need?','When does it end?'),59)
y=note(y,'Run the scene','<b>Reveal.</b> Describe the obstacle and the sign of danger. Give each player the clues their body could detect.')
y=body(y+5,'<b>Test.</b> Ask what they try and what they expect to happen. If their approach clearly works, let it. Roll only where the outcome is uncertain and failure would change the scene.')
y=body(y+5,'<b>Resolve.</b> Apply the agreed cost or describe the change. If the party meets the objective, end the scene.')
y=note(y,'Worked roll   /   3 · 2 · 8','<b>Extreme heat + fragile cargo + living delivery.</b> A seedling must cross a furnace in a glass bell. Cooled ash lines the rim. Fire immunity protects the carrier. What protects the roots?')
y=body(y+5,'<b>Try it.</b> A burrower could cut a cooler route. A web sling could lower the bell through the ash without tilting it.')
check(y);foot('6B   SENSES & SOULS     /     4A   ROLL A NEW SCENE')

scenes('6B','Senses & souls','PRIVATE CLUES    /    OPTIONAL LOCAL MAGIC',[
 ('The Silent Choir',
 'Five stone mouths sing. A sixth has a broken lip. The missing beat pulses through the floor.',
 'The door opens only while all six notes sound. The singer must cross too.',
 'Mimic the note to test it. Shape a reed to the right pitch, then divert a draught through it or rig a bellows.'),
 ('The Invisible Orchard',
 'Only one tree bears a cure. Tell a keen nose that three trunks smell sweet. A climber sees bees circling two of them.',
 'The sick gardener can tolerate one sample. A burrower feels a warm root beneath just one of the two trees.',
 'Compare clues on a map. Test the warmth with melting wax or ask which tree still flowers in frost.'),
 ('The Broken Shrine',
 'Living players see three movable stones. A soul in Limbo sees a broken ring of light that shifts as the stones turn.',
 'In combat, pause the countdown inside the ring. Pay power costs immediately. A mirror reveals the ring to the living.',
 'Use telepathy or the mirror to repair the shrine. On exit, resume counting only in combat. Normal binding, reset and shrine rules apply.')],
 '6A   OBJECTIVES     /     3B   RESCUE & RETURN')

c.save()
