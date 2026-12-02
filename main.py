import json,os,sys,random,urllib.request as Q
U=os.environ["MAKEFUN_ENV_URL"]
D=((1,1),(1,-1),(-1,1),(-1,-1))
def post(p,b):return json.load(Q.urlopen(Q.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
RC=[(i//4,2*(i%4)+(i//4)%2)for i in range(32)]
IX={v:i for i,v in enumerate(RC)}
ST=[[IX.get((r+dr,f+df),-1)for dr,df in D]for r,f in RC]
JP=[[IX.get((r+2*dr,f+2*df),-1)for dr,df in D]for r,f in RC]
def mkv(k,s):return[s*(175 if k else 100+[0,2,4,7,11,16,24,40][r if s>0 else 7-r]+(4 if(r if s>0 else 7-r)==0 else 0)+(5 if 1<f<6 and 1<r<6 else 0))for r,f in RC]
VAL={1:mkv(0,1),2:mkv(1,1),-1:mkv(0,-1),-2:mkv(1,-1)}
PM=dict(zip(".bBwW",(0,1,2,-1,-2)))
RD=random.Random(9)
ZB=[[RD.getrandbits(64)for _ in range(32)]for _ in range(5)]
B=[0]*32;SC=[0];HS=[0];NP=[0]
DS={1:(0,1),2:(0,1,2,3),-1:(2,3),-2:(0,1,2,3)}
CR=lambda p,l:abs(p)==1 and RC[l][0]==(7 if p>0 else 0)
def sw(i,p,d):SC[0]+=d*VAL[p][i];HS[0]^=ZB[p+2][i]
def parse(pos):
 t=pos.split();B[:]=[PM[c]for c in t[0]]
 SC[0]=sum(VAL[p][i]for i,p in enumerate(B)if p);NP[0]=32-B.count(0);HS[0]=0
 for i,p in enumerate(B):HS[0]^=ZB[p+2][i]*(p!=0)
 return 1-2*(t[1]=="w"),int(t[2])
def caps(i,p,path,cp,out):
 ext=False
 for d in DS[p]:
  m=ST[i][d];l=JP[i][d]
  if m>=0 and l>=0 and B[m]*p<0 and B[l]==0:
   ext=True;q=B[m];B[i]=0;B[m]=0;cr=CR(p,l);B[l]=2*p if cr else p
   if cr:out.append((path+(l,),cp+(m,),True))
   else:caps(l,p,path+(l,),cp+(m,),out)
   B[i]=p;B[m]=q;B[l]=0
 if not ext and len(path)>1:out.append((path,cp,False))
def gen(side):
 cs=[]
 for i,p in enumerate(B):
  if p*side>0:caps(i,p,(i,),(),cs)
 if cs:return cs,True
 return[((i,j),(),CR(p,j))for i,p in enumerate(B)if p*side>0 for d in DS[p]for j in[ST[i][d]]if j>=0 and B[j]==0],False
def do(mv):
 path,cp,cr=mv;p=B[path[0]];np=2*p if cr else p
 sw(path[0],p,-1);B[path[0]]=0;tk=[]
 for c in cp:
  q=B[c];tk.append(q);sw(c,q,-1);B[c]=0
 NP[0]-=len(cp);B[path[-1]]=np;sw(path[-1],np,1)
 return p,tk
def undo(mv,sv):
 path,cp,cr=mv;p,tk=sv;np=B[path[-1]]
 sw(path[-1],np,-1);B[path[-1]]=0
 for c,q in zip(cp,tk):B[c]=q;sw(c,q,1)
 NP[0]+=len(cp);B[path[0]]=p;sw(path[0],p,1)
N=[0];BUD=[0];TT={}
class A(Exception):pass
def order(ms,ttm):
 return sorted(ms,key=lambda mv:-(10**6 if mv==ttm else sum(10000+abs(B[c])*200 for c in mv[1])+(5000 if mv[2]else 0)))
def ab(side,dep,al,be,ply,nc):
 N[0]+=1
 if N[0]>BUD[0]:raise A
 if nc>=40:return 0
 ms,iscap=gen(side)
 if not ms:return-99999+ply
 if dep<=0 and not iscap:return(SC[0]*4//3 if NP[0]<=10 else SC[0])*side
 key=HS[0]*2+(side>0);ttm=None
 if dep>0:
  e=TT.get(key)
  if e and e[0]>=dep:
   if e[2]==0:return e[1]
   if e[2]==1:al=max(al,e[1])
   else:be=min(be,e[1])
   if al>=be:return e[1]
   ttm=e[3]
 al0=al;best=-10**9;bm=ms[0];first=True
 for mv in order(ms,ttm):
  sv=do(mv);nnc=0 if mv[1]else nc+1
  if first:v=-ab(-side,dep-1,-be,-al,ply+1,nnc)
  else:
   v=-ab(-side,dep-1,-al-1,-al,ply+1,nnc)
   if al<v<be:v=-ab(-side,dep-1,-be,-al,ply+1,nnc)
  undo(mv,sv);first=False
  if v>best:best=v;bm=mv
  if best>al:al=best
  if al>=be:break
 if dep>0:TT[key]=(dep,best,0 if al0<best<be else(1 if best>=be else 2),bm)
 return best
def choose(pos,legal):
 side,nc=parse(pos)
 if len(legal)==1:return legal[0]
 lm={tuple(IX[(int(s[k+1])-1,"abcdefgh".index(s[k]))]for k in range(0,len(s),2)):s for s in legal}
 BUD[0]=8000 if NP[0]>10 else 20000
 TT.clear();N[0]=0;best=None
 for dep in range(1,40):
  try:
   bv=-10**9;bm=None;al=-10**9;first=True;ms,_=gen(side)
   for mv in order(ms,best):
    if mv[0]not in lm:continue
    sv=do(mv);nnc=0 if mv[1]else nc+1
    if first:v=-ab(-side,dep-1,-10**9,-al,1,nnc)
    else:
     v=-ab(-side,dep-1,-al-1,-al,1,nnc)
     if al<v:v=-ab(-side,dep-1,-10**9,-al,1,nnc)
    undo(mv,sv);first=False
    if v>bv:bv=v;bm=mv
    if bv>al:al=bv
   best=bm
  except A:break
  if abs(bv)>90000:break
 return lm.get(best[0]if best else None,legal[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
