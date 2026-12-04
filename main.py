# checkers
import json,os,random,urllib.request as Q
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):return json.load(Q.urlopen(Q.Request(U+p,data=json.dumps(b).encode())))
RC=[(i>>2,2*(i&3)+(i>>2&1))for i in range(32)]
IX={v:i for i,v in enumerate(RC)}
ST=[[IX.get((r+a,f+b),-1)for a in(1,-1)for b in(1,-1)]for r,f in RC]
W=">__>6BB6#))#*((*,..,(##(!##!ccccGIIG'vv'R]]RMYYMJIIJSBBSICCIP>>P"
PM=[ord(c)+41 for c in W[:32]];PK=[ord(c)+100 for c in W[32:]]
VAL=[[-x for x in t[::-1]]for t in(PK,PM)]+[[0]*32,PM,PK]
R=random.Random(1205)
ZB=[[R.getrandbits(64)for _ in range(32)]for _ in"12345"];ZS=R.getrandbits(64)
S=[0]*6;UNDO=[]
def B(x):return(x&-x).bit_length()-1
def ps(pos):
 bk=wh=kg=sc=hs=0
 for i,c in enumerate(pos[:32]):
  p=(0,1,2,-1,-2)[".bBwW".index(c)]
  if not p:continue
  bk|=(p>0)<<i;wh|=(p<0)<<i;kg|=(abs(p)>1)<<i
  sc+=VAL[p+2][i];hs^=ZB[p+2][i]
 sd=1-2*(pos[33]>"v");hs^=ZS*(sd<0)
 S[:]=[bk,wh,kg,sc,(bk|wh).bit_count(),hs]
 return sd,int(pos[35:])
def jp(i,ds,k,occ,th,f,cm,out,cr):
 ext=0
 for d in ds:
  m=ST[i][d]
  if m<0:continue
  l=ST[m][d]
  if l>=0 and th>>m&1 and not occ>>l&1:
   ext=1
   if not k and l>>2==cr:out.append(f+l*32+(cm|1<<m)*1024)
   else:jp(l,ds,k,occ&~(1<<m),th&~(1<<m),f,cm|1<<m,out,cr)
 if not ext and cm:out.append(f+i*32+cm*1024)
PD=[(2,3),(0,1)]
def gen(sd):
 us,th=(S[0],S[1])if sd>0 else(S[1],S[0])
 occ=us|th;out=[];q=[];m=us
 while m:
  i=B(m);m&=m-1;k=S[2]>>i&1;ds=range(4)if k else PD[sd>0]
  jp(i,ds,k,occ&~(1<<i),th,i,0,out,7*(sd>0))
  for d in ds:
   j=ST[i][d]
   if j>=0 and not occ>>j&1:q.append(i+j*32)
 return(out,1)if out else(q,0)
def do(mv):
 UNDO.append(S[:])
 f=mv&31;t=(mv>>5)&31;cp=mv>>10
 bk,wh,kg,sc,nn,hs=S
 p=(2 if kg>>f&1 else 1)*(1 if bk>>f&1 else-1)
 np=2*p if abs(p)==1 and t>>2 in(0,7)else p
 sc-=VAL[p+2][f];hs^=ZB[p+2][f]^ZB[np+2][t]^ZS
 bk&=~((p>0)<<f);wh&=~((p<0)<<f);kg&=~(1<<f)
 while cp:
  c=B(cp);cp&=cp-1
  q=(2 if kg>>c&1 else 1)*(-1 if p>0 else 1)
  sc-=VAL[q+2][c];hs^=ZB[q+2][c]
  bk&=~((q>0)<<c);wh&=~((q<0)<<c);kg&=~(1<<c);nn-=1
 bk|=(np>0)<<t;wh|=(np<0)<<t;kg|=(abs(np)>1)<<t
 sc+=VAL[np+2][t]
 S[:]=[bk,wh,kg,sc,nn,hs]
G=[0]*4;TT={};KIL=[[0,0]]*256;HIS=[0]*512
A=Exception
def ab(sd,dep,al,be,ply,nc):
 G[0]+=1
 if G[0]>G[1]:raise A
 if nc>=40:return 0
 ms,isc=gen(sd)
 if not ms:return-99999+ply
 if dep<=0 and not isc:return(S[3]+S[3]*(24-S[4])//96)*sd
 hs=S[5];ttm=0
 e=TT.get(hs)if dep>0 else 0
 if e:
  ttm=e[3]
  if e[0]>=dep:
   if e[2]==0:return e[1]
   if e[2]==1:al=max(al,e[1])
   else:be=min(be,e[1])
   if al>=be:return e[1]
 ms.sort(key=lambda mv:-((c:=mv>>10).bit_count()*1000+(c&S[2]).bit_count()*300+(mv==ttm)*10**7+(mv in KIL[ply])*850+HIS[mv&511]//16))
 al0=al;best=-10**6;bm=ms[0]
 nd=dep if len(ms)==1 else dep-1
 for ix,mv in enumerate(ms):
  do(mv);nnc=0 if mv>>10 else nc+1
  red=(1+(ix>=6))if dep>=3 and ix>=3 and mv<1024 else 0
  if ix==0:v=-ab(-sd,nd-red,-be,-al,ply+1,nnc)
  else:
   v=-ab(-sd,nd-red,-al-1,-al,ply+1,nnc)
   if al<v<be:v=-ab(-sd,nd,-be,-al,ply+1,nnc)
  S[:]=UNDO.pop()
  if v>best:best=v;bm=mv
  if best>al:al=best
  if al>=be:
   if mv<1024:KIL[ply]=[mv,KIL[ply][0]];HIS[mv&511]+=dep*dep
   break
 if ply==0:G[2]=bm
 if dep>0:TT[hs]=(dep,best,(best>=be)+(best<=al0)*2,bm)
 return best
def ch(pos,lg,pl):
 sd,nc=ps(pos)
 if len(TT)>3e5:TT.clear()
 if len(lg)==1:return lg[0]
 b=[120,75,55,40][(S[4]>7)+(S[4]>10)+(S[4]>14)]*999>>((pl>99)+(pl>250))
 b=[b,b*2//3,6e3][(G[3]>10e6)+(G[3]>17e6)]
 G[1]=b;G[0]=0
 for dep in range(64):
  try:ab(sd,dep,-10**6,10**6,0,nc)
  except A:break
 best=G[2];G[3]+=G[0]
 f=best&31;t=(best>>5)&31;cm=best>>10
 for s in lg:
  pa=[IX[(int(s[k+1])-1,ord(s[k])-97)]for k in range(0,len(s),2)]
  if pa[0]!=f or pa[-1]!=t:continue
  m2=0
  for a2,b2 in zip(pa,pa[1:]):
   if abs((b2>>2)-(a2>>2))==2:m2|=1<<IX[((a2>>2)+(b2>>2))//2,(RC[a2][1]+RC[b2][1])//2]
  if m2==cm:return s
 return lg[0]
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:mv=ch(g["position"],g["legal_moves"],g["plies"])
  except:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
