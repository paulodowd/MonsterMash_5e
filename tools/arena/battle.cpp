#include <bits/stdc++.h>
using namespace std;
mt19937 rng;
int die(int n){return uniform_int_distribution<int>(1,n)(rng);}
struct Attack{int hit,n,d,b,extra,blunt;};
struct Monster{
 string name; int rank,ac,hp,dex,str,pack,parry,count,prone=0; Attack moves[3];
 bool boar,hob,skel,rage;
};
vector<Monster> deck[11];
struct Actor{
 Monster *m;int hp,ini,limbo=0;bool prone=false,parry=true,boar=true,rage=false;
};
struct Results{
 int win=0,loss=0,death=0,unbound=0,clean=0,rounds=0,upgrade=0,rescue=0,window=0;
 double hp=0;
};
void battle(vector<int>&ranks,int mode, Results& res){
 int n=ranks.size(),live[]={4,n-4},order[8],down=0;
 Actor a[8];bool upgrade=false,window=false,rescue=false;
 for(int i=0;i<n;i++){
  auto &pool=deck[ranks[i]];auto m=&pool[die(pool.size())-1];
  a[i]={m,(mode==3&&i<2)?(m->hp+1)/2:m->hp,die(20)+m->dex};
  order[i]=i;
 }
 shuffle(order,order+n,rng);
 stable_sort(order,order+n,[&](int i,int j){return a[i].ini>a[j].ini;});
 int round=0;
 while(live[0]&&live[1]&&round<100){
  round++;
  for(int pos=0;pos<n&&live[0]&&live[1];pos++){
   int id=order[pos],side=id>=4;
   Actor& x=a[id];auto m=x.m;
   if(!x.hp){if(x.limbo)x.limbo--;continue;}
   x.prone=false;x.parry=true;x.rage=m->rage;
   int target=-1;
   for(int k=0;k<m->count&&live[1-side];k++){
    if(target<0||!a[target].hp){
     int ties=0,score=INT_MAX;
     for(int j=side?0:4;j<(side?4:n);j++)if(a[j].hp){
      int val=(mode==2||(side&&(mode==1||mode==5)))?0:a[j].hp;
      if(val<score){target=j;score=val;ties=1;}
      else if(val==score&&die(++ties)==1)target=j;
     }
    }
    Actor& y=a[target];auto v=y.m;auto atk=m->moves[k];
    int roll=die(20);
    if((m->pack&&live[side]>1)||x.rage||y.rage||y.prone)roll=max(roll,die(20));
    bool crit=roll==20;
    if(roll==1||(!crit&&roll+atk.hit<v->ac))continue;
    if(!crit&&y.parry&&roll+atk.hit<v->ac+v->parry){y.parry=false;continue;}
    int dmg=atk.b;
    for(int q=0;q<=crit;q++){
     for(int j=0;j<atk.n;j++)dmg+=die(atk.d);
     if(atk.extra)dmg+=die(atk.extra);
     if(m->hob&&live[side]>1)dmg+=die(6)+die(6);
    }
    dmg=max(0,dmg)*(1+(v->skel&&atk.blunt));
    y.hp=max(0,y.hp-dmg);
    if(!y.hp&&v->boar&&y.boar&&dmg<=7){y.hp=1;y.boar=false;}
    if(y.hp){if(m->prone&&die(20)+v->str<m->prone)y.prone=true;continue;}
    live[1-side]--;
    if(side){down++;y.limbo=6;continue;}
    if(crit)continue;
    int slot=-1;
    for(int j=0;j<4;j++)if(a[j].limbo&&(slot<0||a[j].limbo<a[slot].limbo))slot=j;
    if(slot>=0){
     window=true;
     if(mode>=4){
      int check=die(20),dc=clamp(7+2*(v->rank-a[slot].m->rank),2,20);
      if(mode==6&&a[slot].limbo>=2){check=max(check,die(20));a[slot].limbo-=2;}
      if(check>=dc){
       a[slot]={v,check==20?v->hp:(v->hp+1)/2,a[slot].ini};
       live[0]++;rescue=true;
      }
      continue;
     }
    }
    if(v->rank>m->rank)upgrade=true;
   }
  }
 }
 res.rounds+=round;res.death+=down>0;res.win+=!live[1];res.loss+=!live[0];
 res.clean+=!live[1]&&!down;res.window+=window;res.rescue+=rescue;
 res.unbound+=!live[1]&&live[0]<4;res.upgrade+=upgrade;
 for(int i=0;i<4;i++)res.hp+=0.25*a[i].hp/a[i].m->hp;
}
int main(){
 ifstream in("profiles.txt");Monster m{};
 while(in>>m.name>>m.rank>>m.ac>>m.hp>>m.dex>>m.str>>m.pack>>m.parry>>m.count){
  for(int i=0;i<m.count;i++){auto& t=m.moves[i];in>>t.hit>>t.n>>t.d>>t.b>>t.extra>>t.blunt;}
  string s=m.name;m.boar=s=="boar";m.hob=s=="hobgoblin";m.skel=s=="skeleton";m.rage=s=="berserker";
  m.prone=s=="wolf"||s=="mastiff"?11:s=="dire-wolf"||s=="worg"?13:0;
  deck[m.rank].push_back(m);
 }
 int seed,mode,N,n;
 while(cin>>seed>>mode>>N>>n){
  vector<int> r(n);for(int&j:r){cin>>j;assert(j>=0&&j<11&&!deck[j].empty());}
  rng.seed(seed);Results z;for(int i=0;i<N;i++)battle(r,mode,z);
  cout<<z.win<<' '<<z.loss<<' '<<z.death<<' '<<z.clean<<' '<<z.rounds<<' '<<z.window<<' '<<z.rescue<<' '<<z.unbound<<' '<<z.upgrade<<' '<<setprecision(12)<<z.hp<<'\n';
 }
}
