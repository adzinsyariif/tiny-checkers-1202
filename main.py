import json,os,random,urllib.request as Q
U=os.environ["MAKEFUN_ENV_URL"]
post=lambda p,b:json.load(Q.urlopen(Q.Request(U+p,data=json.dumps(b).encode())))
RC=[(i>>2,2*(i&3)+(i>>2&1))for i in range(32)]
IX={v:i for i,v in enumerate(RC)}
ST=[[IX.get((r+a,f+b),-1)for a,b in((1,1),(1,-1),(-1,1),(-1,-1))]for r,f in RC]
PD=[(2,3),(0,1)]
W=":AA:0770*11*,33,.55.,33,$++$*11*#//#)55)-99-/;;//;;/-99-)55)#//#"
PM=[ord(c)+55 for c in W[:32]];PK=[ord(c)+130 for c in W[32:]]
VAL=[[-x for x in t[::-1]]for t in(PK,PM)]+[[0]*32,PM,PK]
R=random.Random(20261205)
ZB=[[R.getrandbits(64)for _ in range(32)]for _ in range(5)];ZS=ZB[2][0]
S=[0]*6;UN=[]
def B(x):return(x&-x).bit_length()-1
def jp(i,ds,k,oc,th,f,cm,o,cr):
 ex=0
 for d in ds:
  m=ST[i][d];l=ST[m][d]if m+1 else-1
  if l+1 and th>>m&1 and not oc>>l&1:
   ex=1
   if not k and l>>2==cr:o+=f+l*32+(cm|1<<m)*1024,
   else:jp(l,ds,k,oc^(1<<m),th^(1<<m),f,cm|1<<m,o,cr)
 if not ex and cm:o+=f+i*32+cm*1024,
def gen(sd):
 us=S[sd<0];th=S[sd>0];oc=us|th;o=[];q=[];m=us
 while m:
  i=B(m);m&=m-1;k=S[2]>>i&1;ds=range(4)if k else PD[sd>0]
  jp(i,ds,k,oc^(1<<i),th,i,0,o,7*(sd>0))
  for d in ds:
   j=ST[i][d]
   if j+1 and not oc>>j&1:q+=i+j*32,
 return o or q,o!=[]
def do(mv):
 UN.append(S[:]);f=mv&31;t=(mv>>5)&31;cp=mv>>10
 bk,wh,kg,sc,nn,hs=S
 p=(1+(kg>>f&1))*(1 if bk>>f&1 else-1)
 np=2*p if p*p==1 and t>>2 in(0,7)else p
 sc-=VAL[p+2][f];hs^=ZB[p+2][f]^ZB[np+2][t]^ZS
 bk&=~(1<<f);wh&=~(1<<f);kg&=~(1<<f)
 while cp:
  c=B(cp);cp&=cp-1;q=(1+(kg>>c&1))*(1 if p<0 else-1)
  sc-=VAL[q+2][c];hs^=ZB[q+2][c]
  bk&=~(1<<c);wh&=~(1<<c);kg&=~(1<<c);nn-=1
 bk|=(np>0)<<t;wh|=(np<0)<<t;kg|=(np*np>1)<<t;sc+=VAL[np+2][t]
 S[:]=[bk,wh,kg,sc,nn,hs]
G=[0]*4;TT={};HIS=[0]*512;KIL=[0]*256;A=Exception
def ab(sd,dep,al,be,ply,nc):
 G[0]+=1
 if G[0]>G[1]:raise A
 if nc>=40:return 0
 ms,isc=gen(sd)
 if not ms:return-99999+ply
 if dep<=0 and not isc:
  bk,wh,kg,sc,nn,hs=S;oc=bk|wh;mb=0
  for bb,sg in((bk,1),(wh,-1)):
   m=bb
   while m:
    i=B(m);m&=m-1
    for d in(range(4)if kg>>i&1 else PD[sg>0]):
     j=ST[i][d]
     if j+1 and not oc>>j&1:mb+=sg
  sc+=mb*(4 if nn<=10 else 2)
  if nn<12:sc+=((bk&kg).bit_count()-(wh&kg).bit_count())*(12-nn)*6
  return sc*sd
 hs=S[5];tm=0;e=TT.get(hs)if dep else 0
 if e:
  tm=e[3]
  if e[0]>=dep:
   if e[2]==0:return e[1]
   al,be=(max(al,e[1]),be)if e[2]==1 else(al,min(be,e[1]))
   if al>=be:return e[1]
 if dep>2 and ply and not isc and S[4]>8:
  S[5]^=ZS;v=-ab(-sd,dep-3,-be,-be+1,ply+1,nc+1);S[5]^=ZS
  if v>=be:return be
 ms.sort(key=lambda mv:-((mv>>10).bit_count()*999+(mv==tm)*10**7+(mv==KIL[ply])*850+min(HIS[mv&511]>>4,800)))
 a0=al;bs=-10**6;bm=ms[0];nd=dep-(len(ms)>1)
 for ix,mv in enumerate(ms):
  do(mv);n2=0 if mv>>10 else nc+1
  red=(1+(ix>5))if dep>2 and ix>2 and mv<1024 else 0
  if ix==0:v=-ab(-sd,nd-red,-be,-al,ply+1,n2)
  else:
   v=-ab(-sd,nd-red,-al-1,-al,ply+1,n2)
   if al<v<be:v=-ab(-sd,nd,-be,-al,ply+1,n2)
  S[:]=UN.pop()
  if v>bs:bs=v;bm=mv
  if bs>al:al=bs
  if al>=be:
   if mv<1024:KIL[ply]=mv;HIS[mv&511]+=dep*dep
   break
 if ply==0:G[2]=bm
 if dep>0:TT[hs]=(dep,bs,(bs>=be)+(bs<=a0)*2,bm)
 return bs
def ch(pos,lg,pl):
 bk=wh=kg=sc=hs=0
 for i,c in enumerate(pos[:32]):
  p=(0,1,2,-1,-2)[".bBwW".index(c)]
  if p:
   bk|=(p>0)<<i;wh|=(p<0)<<i;kg|=(p*p>1)<<i;sc+=VAL[p+2][i];hs^=ZB[p+2][i]
 sd=1-2*(pos[33]>"v");hs^=ZS*(sd<0);S[:]=[bk,wh,kg,sc,(bk|wh).bit_count(),hs]
 nc=int(pos[35:])
 if len(TT)>3e5:TT.clear()
 if len(lg)==1:return lg[0]
 b=[12,7,5,4][(S[4]>7)+(S[4]>10)+(S[4]>14)]*9999>>((pl>99)+(pl>250))
 b=[b,b*2//3,5500][(G[3]>10e6)+(G[3]>13e6)]
 G[1]=b;G[0]=0
 for dep in range(64):
  try:ab(sd,dep,-10**6,10**6,0,nc)
  except A:break
 bs=G[2];G[3]+=G[0];f=bs&31;t=(bs>>5)&31;cm=bs>>10
 for s in lg:
  pa=[IX[(int(s[k+1])-1,ord(s[k])-97)]for k in range(0,len(s),2)]
  if pa[0]==f and pa[-1]==t and sum(abs(b2-a2)>5 for a2,b2 in zip(pa,pa[1:]))==cm.bit_count():return s
 return lg[0]
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  mv=ch(g["position"],g["legal_moves"],g["plies"])
  g=post("/move",{"game":g["game"],"move":mv})
