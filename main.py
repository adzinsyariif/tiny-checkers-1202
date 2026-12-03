import json,os,urllib.request as Q
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):return json.load(Q.urlopen(Q.Request(U+p,data=json.dumps(b).encode())))
RC=[(i>>2,2*(i&3)+(i>>2)%2)for i in range(32)]
IX={v:i for i,v in enumerate(RC)}
D=((1,1),(1,-1),(-1,1),(-1,-1))
ST=[[IX.get((r+a,f+b),-1)for a,b in D]for r,f in RC]
PM=[98,106,103,106,103,103,103,101,104,111,111,106,110,115,115,108,113,120,120,115,122,127,127,120,130,132,132,132,100,100,100,98]
PK=[300+(min(f,7-f)+min(r,7-r))*4 for r,f in RC]
VAL=[[-x for x in PK[::-1]],[-x for x in PM[::-1]],0,PM,PK]
S=[0]*5;UNDO=[]
def ps(pos):
 bk=wh=kg=sc=0
 for i,c in enumerate(pos[:32]):
  p=[0,1,2,-1,-2][".bBwW".index(c)]
  if not p:continue
  if p>0:bk|=1<<i
  else:wh|=1<<i
  if abs(p)==2:kg|=1<<i
  sc+=VAL[p+2][i]
 S[:]=[bk,wh,kg,sc,(bk|wh).bit_count()]
 return 1-2*(pos[33]=="w"),int(pos[35:])
def jp(i,dirs,k,occ,them,f,cm,out,cr):
 ext=False
 for d in dirs:
  m=ST[i][d]
  if m<0:continue
  l=ST[m][d]
  if l>=0 and them>>m&1 and not occ>>l&1:
   ext=True
   if not k and l>>2==cr:out.append(f+l*32+(cm|1<<m)*1024)
   else:jp(l,dirs,k,occ&~(1<<m),them&~(1<<m),f,cm|1<<m,out,cr)
 if not ext and cm:out.append(f+i*32+cm*1024)
PD=[(2,3),(0,1)]
def gen(sd):
 us,them=(S[0],S[1])if sd>0 else(S[1],S[0])
 occ=us|them;cr=7*(sd>0);out=[];m=us
 while m:
  i=(m&-m).bit_length()-1;m&=m-1
  k=S[2]>>i&1
  jp(i,range(4)if k else PD[sd>0],k,occ&~(1<<i),them,i,0,out,cr)
 if out:return out,True
 m=us
 while m:
  i=(m&-m).bit_length()-1;m&=m-1
  k=S[2]>>i&1
  for d in(range(4)if k else PD[sd>0]):
   j=ST[i][d]
   if j>=0 and not occ>>j&1:out.append(i+j*32)
 return out,False
def do(m):
 UNDO.append(S[:])
 f=m&31;t=(m>>5)&31;cp=m>>10
 bk,wh,kg,sc,nn=S
 p=(2 if kg>>f&1 else 1)*(1 if bk>>f&1 else-1)
 np=2*p if abs(p)==1 and t>>2 in(0,7)else p
 sc-=VAL[p+2][f]
 if p>0:bk&=~(1<<f)
 else:wh&=~(1<<f)
 kg&=~(1<<f)
 while cp:
  c=(cp&-cp).bit_length()-1;cp&=cp-1
  q=(2 if kg>>c&1 else 1)*(-1 if p>0 else 1)
  sc-=VAL[q+2][c]
  if q>0:bk&=~(1<<c)
  else:wh&=~(1<<c)
  kg&=~(1<<c);nn-=1
 if np>0:bk|=1<<t
 else:wh|=1<<t
 if abs(np)==2:kg|=1<<t
 sc+=VAL[np+2][t]
 S[:]=[bk,wh,kg,sc,nn]
def ev(sd):return(S[3]*4//3 if S[4]<=10 else S[3])*sd
G=[0,0,0,0];TT={};KIL=[[None,None]for _ in range(128)]
class A(Exception):pass
def ab(sd,dep,al,be,ply,nc):
 G[0]+=1
 if G[0]>G[1]:raise A
 if nc>=40:return 0
 ms,iscap=gen(sd)
 if not ms:return-99999+ply
 if dep<=0 and not iscap:return ev(sd)
 key=(S[0],S[1],S[2],sd);ttm=None
 if ply==0:G[2]=key
 if dep>0:
  e=TT.get(key)
  if e:
   ttm=e[3]
   if e[0]>=dep:
    if e[2]==0:return e[1]
    if e[2]==1:al=max(al,e[1])
    else:be=min(be,e[1])
    if al>=be:return e[1]
 ms.sort(key=lambda mv:(mv==ttm,(mv>>10).bit_count()*1100+((mv>>10)&S[2]).bit_count()*200+(700 if mv==KIL[ply][0]else 600 if mv==KIL[ply][1]else 0)),reverse=True)
 al0=al;best=-10**6;bm=ms[0]
 nd=dep-1
 for idx,mv in enumerate(ms):
  do(mv);nnc=0 if mv>>10 else nc+1
  red=1 if dep>=3 and idx>=3 and not mv>>10 else 0
  if idx==0:v=-ab(-sd,nd-red,-be,-al,ply+1,nnc)
  else:
   v=-ab(-sd,nd-red,-al-1,-al,ply+1,nnc)
   if al<v<be:v=-ab(-sd,nd,-be,-al,ply+1,nnc)
  S[:]=UNDO.pop()
  if v>best:best=v;bm=mv
  if best>al:al=best
  if al>=be:
   if not mv>>10:KIL[ply]=[mv,KIL[ply][0]]
   break
 if dep>0:
  if len(TT)>3e5:TT.clear()
  TT[key]=(dep,best,0 if al0<best<be else(1 if best>=be else 2),bm)
 return best
def ch(pos,lg,pl):
 sd,nc=ps(pos)
 if len(lg)==1:return lg[0]
 b=(26e3 if S[4]>10 else 52e3 if S[4]>7 else 12e4)//(2 if pl>100 else 1)//(2 if pl>220 else 1)
 if G[3]>9e6:b=b*2//3
 if G[3]>17e6:b=4000
 G[1]=b;G[0]=0;best=None
 for dep in range(1,64):
  try:v=ab(sd,dep,-10**6,10**6,0,nc)
  except A:break
  e=TT.get(G[2])
  if e:best=e[3]
 G[3]+=G[0]
 if not best:return lg[0]
 f=best&31;t=(best>>5)&31
 for s in lg:
  pa=[IX[(int(s[k+1])-1,"abcdefgh".index(s[k]))]for k in range(0,len(s),2)]
  if pa[0]==f and pa[-1]==t:return s
 return lg[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"],g["plies"])})
