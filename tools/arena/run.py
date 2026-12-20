"""Rebuild and simulate the printed encounter card. Python standard library + g++."""
import subprocess as sp,csv,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
sp.run(['g++','-O3','-std=c++17','battle.cpp','-o','battle'],check=True)
cr=['0','1/8','1/4','1/2','1','2','3','4','5','6','7']
xp=[10,25,50,100,200,450,700,1100,1800,2300,2900]
names=['Solo','Pair','Trio','Pack','Escort','Band']
weights=[3,4,3,3,4,3]
modes=['focus','scattered_foes','both_random','two_wounded','binding','scatter_bind','reach']
def foes(i):
 if not i:return [[1],[0,0],[0]*3,[0]*2,[0]*3,[1,0]]
 def p(k):return min(range(min(i+3,len(xp))),key=lambda j:abs(xp[j]*100-4*xp[i]*k))
 return [[p(65)],[p(31)]*2,[p(19)]*3,[p(13)]*4,[p(36),p(11),p(11)],[p(24)]+[p(9)]*3]
parties={c:[i]*4 for i,c in enumerate(cr[:9])}
parties.update({'mix_low':[0,1,2,3],'mix_mid':[4,5,6,7],'mix_wide':[0,1,4,8]})
def which(a):return min(range(9),key=lambda i:abs(xp[i]*4-sum(xp[j] for j in a)))
jobs=[];meta=[]
def job(label,team,r,f,b,mode,N):
 seed=20261219+len(jobs)
 jobs.append(' '.join(map(str,[seed,mode,N,len(team+b)]+team+b)))
 meta.append([label,' '.join(cr[i] for i in team),cr[r],f,' '.join(cr[i] for i in b),modes[mode],N,seed])
N=int(os.environ.get('N','10000'))
for label,team in parties.items():
 r=which(team)
 for m in range(5):
  for f,b in zip(names,foes(r)):job(label,team,r,f,b,m,N)
for r in range(9):
 job('mirror',[r]*4,r,'Mirror',[r]*4,0,N)
 for f,b in zip(names,foes(max(r-1,0))):job('easier_'+cr[r],[r]*4,max(r-1,0),f,b,0,N)
for r in range(9):
 for b in [[r],[r]*2,[r]*3,[r]*4,[r+1],[r+1,r],[r+1,r,r],[r+1,r+1],[r+2],[r+2,r],[r+2,r,r]]:
  job('probe_'+cr[r],[r]*4,r,'Probe',b,0,N)
for label,team in parties.items():
 r=which(team)
 for m in [5,6]:
  for f,b in zip(names,foes(r)):job(label,team,r,f,b,m,N)
 for f,b in zip(names,foes(max(0,r-1))):job('wounded_easy_'+label,team,max(0,r-1),f,b,3,N)
 for m in [1,4,5]:job('trial_'+label,team,r,'TrioTest',[r]*3,m,N)
out=sp.run(['./battle'],input='\n'.join(jobs)+'\n',text=True,capture_output=True,check=True).stdout.splitlines()
assert len(out)==len(meta)
fields='win loss death clean rounds window rescue unbound upgrade hp'.split()
data=[]
with open('cells.csv','w') as fp:
 w=csv.writer(fp);w.writerow('party players card_row formation enemies mode trials seed'.split()+fields)
 for h,line in zip(meta,out):
  z=[float(x)/N for x in line.split()]
  assert z[0]+z[1]<=1.000001 and z[3]<=z[0]
  data.append((h,z));w.writerow(h+z)
with open('summary.csv','w') as fp:
 w=csv.writer(fp);w.writerow(['party','mode']+fields)
 for label,m in dict.fromkeys((h[0],h[5]) for h,z in data if h[3] in names):
  rows=[z for h,z in data if h[0]==label and h[5]==m]
  assert len(rows)==6
  w.writerow([label,m]+[round(sum(v*k for v,k in zip(col,weights))/20,7) for col in zip(*rows)])
print(len(jobs)*N,'fights')
