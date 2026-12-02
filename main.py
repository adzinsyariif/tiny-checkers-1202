import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(urllib.request.urlopen(r))
RC=[(i//4,2*(i%4)+(i//4)%2)for i in range(32)]
IX={v:i for i,v in enumerate(RC)}
ST=[];JP=[]
for r,f in RC:
 ST.append([IX.get((r+dr,f+df),-1)for dr,df in((1,1),(1,-1),(-1,1),(-1,-1))])
 JP.append([IX.get((r+2*dr,f+2*df),-1)for dr,df in((1,1),(1,-1),(-1,1),(-1,-1))])
MID={(a,JP[a][d]):ST[a][d]for a in range(32)for d in range(4)if JP[a][d]>=0}
ADV=[0,1,3,6,10,15,22,0]
def mkv(king,sgn):
 v=[]
 for r,f in RC:
  c=4 if 2<=f<=5 and 2<=r<=5 else 0
  if king:v.append(sgn*(300+c*2))
  else:
   pr=r if sgn>0 else 7-r
   v.append(sgn*(100+ADV[pr]+c+(3 if pr==0 else 0)-(2 if f in(0,7)else 0)))
 return v
VAL={1:mkv(0,1),2:mkv(1,1),-1:mkv(0,-1),-2:mkv(1,-1)}
PM=dict(zip(".bBwW",(0,1,2,-1,-2)))
def parse(pos):
 t=pos.split()
 return [PM[c]for c in t[0]],1 if t[1]=="b"else-1
def caps(b,i,p,path,out):
 ds=(0,1,2,3)if abs(p)==2 else((0,1)if p>0 else(2,3))
 ext=False
 for d in ds:
  m=ST[i][d];l=JP[i][d]
  if m>=0 and l>=0 and b[m]*p<0 and b[l]==0:
   ext=True;nb=b[:];nb[i]=0;nb[m]=0
   crown=(p==1 and RC[l][0]==7)or(p==-1 and RC[l][0]==0)
   nb[l]=2*p if crown else p
   if crown:out.append(path+(l,))
   else:caps(nb,l,p,path+(l,),out)
 if not ext and len(path)>1:out.append(path)
def gen(b,side):
 cs=[]
 for i,p in enumerate(b):
  if p*side>0:caps(b,i,p,(i,),cs)
 if cs:return cs,True
 ms=[]
 for i,p in enumerate(b):
  if p*side>0:
   ds=(0,1,2,3)if abs(p)==2 else((0,1)if p>0 else(2,3))
   for d in ds:
    j=ST[i][d]
    if j>=0 and b[j]==0:ms.append((i,j))
 return ms,False
def app(b,m):
 nb=b[:];p=nb[m[0]];nb[m[0]]=0
 for a,c in zip(m,m[1:]):
  md=MID.get((a,c),-1)
  if md>=0:nb[md]=0
 if p==1 and RC[m[-1]][0]==7:p=2
 if p==-1 and RC[m[-1]][0]==0:p=-2
 nb[m[-1]]=p;return nb
def ev(b):
 s=0;n=0;mob=0
 for i,p in enumerate(b):
  if p:
   s+=VAL[p][i];n+=1
   ds=(0,1,2,3)if abs(p)==2 else((0,1)if p>0 else(2,3))
   for d in ds:
    j=ST[i][d]
    if j>=0 and b[j]==0:mob+=2 if p>0 else-2
 s+=mob
 return s*3//2 if n<=8 else s
N=[0];BUD=16000;TT={};H={};K={}
class Abort(Exception):pass
def order(b,ms,ttm,ply):
 kl=K.get(ply,())
 def k(m):
  v=H.get((m[0],m[-1]),0)
  if m==ttm:v+=1000000
  elif m in kl:v+=100000
  for a,c in zip(m,m[1:]):
   md=MID.get((a,c),-1)
   if md>=0:v+=10000+abs(b[md])*100
  if abs(b[m[0]])==1 and RC[m[-1]][0]in(0,7):v+=5000
  return-v
 return sorted(ms,key=k)
def ab(b,side,dep,al,be,ply):
 N[0]+=1
 if N[0]>BUD:raise Abort()
 ms,iscap=gen(b,side)
 if not ms:return-99999+ply
 if dep<=0 and not iscap:return ev(b)*side
 key=(tuple(b),side);ttm=None
 if dep>0:
  e=TT.get(key)
  if e and e[0]>=dep:
   if e[2]==0:return e[1]
   if e[2]==1:al=max(al,e[1])
   else:be=min(be,e[1])
   if al>=be:return e[1]
   ttm=e[3]
 al0=al;best=-10**9;bm=ms[0]
 for m in order(b,ms,ttm,ply):
  v=-ab(app(b,m),-side,dep-1,-be,-al,ply+1)
  if v>best:best=v;bm=m
  if best>al:al=best
  if al>=be:
   H[(m[0],m[-1])]=H.get((m[0],m[-1]),0)+dep*dep
   kl=K.setdefault(ply,[])
   if m not in kl:kl.insert(0,m);del kl[2:]
   break
 if dep>0:
  fl=0 if al0<best<be else(1 if best>=be else 2)
  TT[key]=(dep,best,fl,bm)
 return best
def choose(pos,legal):
 b,side=parse(pos)
 if len(legal)==1:return legal[0]
 lm={}
 for s in legal:
  lm[tuple(IX[(int(s[k+1])-1,F.index(s[k]))]for k in range(0,len(s),2))]=s
 TT.clear();H.clear();K.clear();N[0]=0
 best=None;bv=0
 for dep in range(1,30):
  try:
   bv=-10**9;bm=None;al=-10**9
   ms,_=gen(b,side)
   for m in order(b,ms,best,0):
    if m not in lm:continue
    v=-ab(app(b,m),-side,dep-1,-10**9,-al,1)
    if v>bv:bv=v;bm=m
    if bv>al:al=bv
   best=bm
  except Abort:break
  if abs(bv)>90000:break
 return lm.get(best,legal[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
