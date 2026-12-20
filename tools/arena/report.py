from pathlib import Path
import csv
from statistics import mean
root=Path(__file__).resolve().parent
def read(s):
 with open(root/s) as f:return list(csv.DictReader(f))
cells=read('cells.csv')
S={(a['party'],a['mode']):a for a in read('summary.csv')}
teams={a['party']:a['players'] for a in cells if a['mode']=='focus' and a['formation']=='Solo' and not a['party'].startswith('easier_')}
def pct(d,k='win'):return f"{100*float(d[k]):.1f}"
def row(*args): output.append('| '+' | '.join(args)+' |')
def table(title,labels):
 output.extend(['','## '+title,''])
 row('Party',*labels);row('---',*['---:']*len(labels))
def label(i):return teams[i].replace(' ', ' · ') if 'mix' in i else '4 × '+i
output=['# Monster encounters | Playtest report', '',f"{sum(int(v['trials']) for v in cells):,} fights across {len(cells)} cells. Each cell has {cells[0]['trials']} independent draws. Figures are percentages except rounds. See README.md for protocol and limitations.",'','**Decision.** Keep the CR 0 starter table under observation. Treat the main table as favourable for a fresh melee party. Test three enemies at party CR as a harder option. Decide enemy targeting before rolling. Watch the proportion of wins that leave someone out, especially for mixed parties.']
table('Original card · full HP, both sides focus, no binding',['Win','Any death','Clean win','Rounds','HP left','Binding opportunity','Upgrade opportunity'])
for i in teams:
 d=S[i,'focus'];row(label(i),pct(d),pct(d,'death'),pct(d,'clean'),f"{float(d['rounds']):.2f}",pct(d,'hp'),pct(d,'window'),pct(d,'upgrade'))
table('Win by d20 formation · same baseline',['Solo','Pair','Trio','Pack','Escort','Band'])
for i in teams:row(label(i),*[pct(x) for x in cells if x['party']==i and x['mode']=='focus'])
table('Win by policy · original row except last column',['Focus','Random foes','Both random','Binding','Binding + Reach','Two wounded','Wounded, easier'])
for i in teams:row(label(i),*[pct(S[i,j]) for j in ('focus','scattered_foes','both_random','binding','reach','two_wounded')],pct(S['wounded_easy_'+i,'two_wounded']))
table('At least one missing player among wins · includes active Limbo',['No binding','Binding','Binding + Reach','Random foes + binding'])
for i in teams:
 row(label(i),*[f"{100*float(d['unbound'])/float(d['win']):.1f}" for d in [S[i,j] for j in ['focus','binding','reach','scatter_bind']]])
table('Alternative opponents · full HP, focus, no binding',['Three same CR','One up a step + two same CR','Four same CR control'])
for i in list(teams)[:9]:
 a=[x for x in cells if x['party']=='probe_'+i]
 row(label(i),pct(a[2]),pct(a[6]),pct(next(x for x in cells if x['party']=='mirror' and x['card_row']==i)))
output.extend(['','A step follows the CR ladder, including fractional CR. Tables use d20 weights except individual formations and fixed alternatives. Trials assume each creature can always reach every other creature. Precision reflects random sampling only. No real campaigns were observed.'])
(root/'Encounter-Results.md').write_text('\n'.join(output)+'\n')
assert all(abs(float(d['win'])+float(d['loss'])-1)<1e-7 for d in cells)
