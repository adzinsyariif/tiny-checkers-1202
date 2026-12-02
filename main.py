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
  r1,f1=r+dr,f+df
  s.append(IX.get((r1,f1),-1))
  j.append(IX.get((r+2*dr,f+2*df),-1))
 ST.append(s);JP.append(j)
def sqn(i):
 r,f=RC[i];return F[f]+str(r+1)
def parse(pos):
 t=pos.split();b=[]
 for c in t[0]:b.append({".":0,"b":1,"B":2,"w":-1,"W":-2}[c])
 return b,1 if t[1]=="b" else -1
def caps(b,i,p,path,out):
 r=RC[i][0];ds=(0,1,2,3) if abs(p)==2 else ((0,1) if p>0 else (2,3))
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
 if cs:return cs
 ms=[]
 for i,p in enumerate(b):
  if p*side>0:
   ds=(0,1,2,3) if abs(p)==2 else ((0,1) if p>0 else (2,3))
   for d in ds:
    j=ST[i][d]
    if j>=0 and b[j]==0:ms.append((i,j))
 return ms
def app(b,m):
 nb=b[:];p=nb[m[0]];nb[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(RC[a][0]-RC[c][0])==2:
   mid=IX[((RC[a][0]+RC[c][0])//2,(RC[a][1]+RC[c][1])//2)];nb[mid]=0
 if p==1 and RC[m[-1]][0]==7:p=2
 if p==-1 and RC[m[-1]][0]==0:p=-2
 nb[m[-1]]=p;return nb
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p:
   r,f=RC[i];a=100 if abs(p)==1 else 300
   if abs(p)==1:a+= (r if p>0 else 7-r)*5
   s+=a if p>0 else -a
 return s
def ab(b,side,dep,al,be):
 ms=gen(b,side)
 if not ms:return -99999-dep
 if dep==0:return ev(b)*side
 best=-10**9
 for m in ms:
  v=-ab(app(b,m),-side,dep-1,-be,-al)
  if v>best:best=v
  if best>al:al=best
  if al>=be:break
 return best
def choose(pos,legal):
 b,side=parse(pos)
 if len(legal)==1:return legal[0]
 lm={}
 for s in legal:
  path=tuple(IX[(int(s[k+1])-1,F.index(s[k]))] for k in range(0,len(s),2))
  lm[path]=s
 best=None;bv=-10**9
 for m in gen(b,side):
  if m not in lm:continue
  v=-ab(app(b,m),-side,6,-10**9,10**9)
  if v>bv:bv=v;best=lm[m]
 return best or legal[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(g["game"],g.get("outcome"),file=sys.stderr)
