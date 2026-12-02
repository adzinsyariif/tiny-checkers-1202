import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(urllib.request.urlopen(r))
RC=[(i//4,2*(i%4)+(i//4)%2) for i in range(32)]
IX={v:i for i,v in enumerate(RC)}
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
ST=[];JP=[]
for i,(r,f) in enumerate(RC):
 s=[];j=[]
 for dr,df in D:
  s.append(IX.get((r+dr,f+df),-1));j.append(IX.get((r+2*dr,f+2*df),-1))
 ST.append(s);JP.append(j)
MID=[[IX.get(((RC[a][0]+RC[c][0])//2,(RC[a][1]+RC[c][1])//2),-1) if abs(RC[a][0]-RC[c][0])==2 else -1 for c in range(32)] for a in range(32)]
def sqn(i):
 r,f=RC[i];return F[f]+str(r+1)
def parse(pos):
 t=pos.split();b=[]
 for c in t[0]:b.append({".":0,"b":1,"B":2,"w":-1,"W":-2}[c])
 return b,1 if t[1]=="b" else -1
def caps(b,i,p,path,out):
 ds=(0,1,2,3) if abs(p)==2 else ((0,1) if p>0 else (2,3))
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
   ds=(0,1,2,3) if abs(p)==2 else ((0,1) if p>0 else (2,3))
   for d in ds:
    j=ST[i][d]
    if j>=0 and b[j]==0:ms.append((i,j))
 return ms,False
def app(b,m):
 nb=b[:];p=nb[m[0]];nb[m[0]]=0
 for a,c in zip(m,m[1:]):
  md=MID[a][c]
  if md>=0:nb[md]=0
 if p==1 and RC[m[-1]][0]==7:p=2
 if p==-1 and RC[m[-1]][0]==0:p=-2
 nb[m[-1]]=p;return nb
ADV=[0,1,3,6,10,15,22,0]
def ev(b):
 s=0;nb=nw=0
 for i,p in enumerate(b):
  if p:
   r,f=RC[i]
   if abs(p)==1:
    a=100+ADV[r if p>0 else 7-r]+(4 if 2<=f<=5 and 2<=r<=5 else 0)+(3 if r==(0 if p>0 else 7) else 0)
   else:
    a=300+(6 if 2<=f<=5 and 2<=r<=5 else 0)
   if p>0:s+=a;nb+=1
   else:s-=a;nw+=1
 if nb+nw<=8:s=s*3//2
 return s
NODES=[0];BUDGET=30000
class Abort(Exception):pass
TT={}
def order(b,ms,ttm):
 def k(m):
  v=0
  if m==ttm:v+=1000000
  for a,c in zip(m,m[1:]):
   md=MID[a][c]
   if md>=0:v+=1000+abs(b[md])*100
  if abs(b[m[0]])==1 and RC[m[-1]][0] in(0,7):v+=500
  return -v
 return sorted(ms,key=k)
def ab(b,side,dep,al,be,ply):
 NODES[0]+=1
 if NODES[0]>BUDGET:raise Abort()
 ms,iscap=gen(b,side)
 if not ms:return -99999+ply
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
 for m in order(b,ms,ttm):
  v=-ab(app(b,m),-side,dep-1,-be,-al,ply+1)
  if v>best:best=v;bm=m
  if best>al:al=best
  if al>=be:break
 if dep>0:
  fl=0 if al0<best<be else (1 if best>=be else 2)
  TT[key]=(dep,best,fl,bm)
 return best
def choose(pos,legal):
 b,side=parse(pos)
 if len(legal)==1:return legal[0]
 lm={}
 for s in legal:
  lm[tuple(IX[(int(s[k+1])-1,F.index(s[k]))] for k in range(0,len(s),2))]=s
 TT.clear();NODES[0]=0
 best=None
 for dep in range(1,30):
  try:
   bv=-10**9;bm=None;al=-10**9
   ms,_=gen(b,side)
   for m in order(b,ms,best):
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
 print(g["game"],g.get("outcome"),file=sys.stderr)
