import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
SQ=[(i//4,(i%4)*2+(i//4&1)) for i in range(32)]
NM=[chr(97+f)+str(r+1) for r,f in SQ]
def ix(r,f): return r*4+f//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
D=((1,-1),(1,1),(-1,-1),(-1,1))
ST=[[ix(r+dr,f+dc) for dr,dc in D] for r,f in SQ]
JM=[[(ix(r+dr,f+dc),ix(r+2*dr,f+2*dc)) for dr,dc in D] for r,f in SQ]
TT={};N=0;L=40000
class AB(Exception): pass
def cap(b,i,p,o,t):
 v=b[i];ds=(0,1,2,3) if v*v==4 else (0,1) if t>0 else (2,3);f=0
 for d in ds:
  m,l=JM[i][d]
  if m>=0 and b[m]*t<0 and l>=0 and not b[l]:
   r=SQ[l][0]
   if v*v==1 and ((t>0 and r==7) or (t<0 and r==0)): o.append(p+[l]);f=1;continue
   x=b[m];b[i]=0;b[m]=0;b[l]=v;cap(b,l,p+[l],o,t);b[l]=0;b[m]=x;b[i]=v;f=1
 if not f and len(p)>1: o.append(p)
def caps(b,t):
 o=[]
 for i,v in enumerate(b):
  if v*t>0: cap(b,i,[i],o,t)
 return o
def gen(b,t):
 c=caps(b,t)
 if c: return c
 o=[]
 for i,v in enumerate(b):
  if v*t>0:
   ds=(0,1,2,3) if v*v==4 else (0,1) if t>0 else (2,3)
   for d in ds:
    l=ST[i][d]
    if l>=0 and not b[l]: o.append([i,l])
 return o
def ap(b,p):
 nb=list(b);v=nb[p[0]];nb[p[0]]=0
 for a,z in zip(p,p[1:]):
  if SQ[z][0]-SQ[a][0] in (2,-2): nb[(SQ[a][0]+SQ[z][0])//2*4+(SQ[a][1]+SQ[z][1])//4]=0
 if v*v==1 and ((v>0 and SQ[p[-1]][0]==7) or (v<0 and SQ[p[-1]][0]==0)): v*=2
 nb[p[-1]]=v;return nb
def ev(b,t):
 s=0
 for i,v in enumerate(b):
  if v==1: s+=100+9*SQ[i][0]+(8 if SQ[i][0]==0 else 0)
  elif v==2: s+=300
  elif v==-1: s-=100+9*(7-SQ[i][0])+(8 if SQ[i][0]==7 else 0)
  elif v==-2: s-=300
 return s*t
def qs(b,a,be,t):
 global N
 s=ev(b,t)
 if s>=be: return s
 if s>a: a=s
 for m in caps(b,t):
  N+=1
  if N>L: raise AB
  v=-qs(ap(b,m),-be,-a,-t)
  if v>=be: return v
  if v>a: a=v
 return a
def od(ms,b,t):
 o=sorted(ms,key=lambda m:-len(m));e=TT.get((tuple(b),t))
 if e and e[3] in o: o.remove(e[3]);o.insert(0,e[3])
 return o
def sr(b,d,a,be,t):
 global N
 N+=1
 if N>L: raise AB
 if d<=0: return qs(b,a,be,t)
 ms=gen(b,t)
 if not ms: return -100000-d
 k=(tuple(b),t);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0: return e[1]
  if e[2]==1: a=max(a,e[1])
  else: be=min(be,e[1])
  if a>=be: return e[1]
 a0=a;bv=-10**9;bm=ms[0]
 for m in od(ms,b,t):
  v=-sr(ap(b,m),d-1,-be,-a,-t)
  if v>bv: bv,bm=v,m
  if v>a: a=v
  if a>=be: break
 fl=2 if bv<=a0 else 1 if bv>=be else 0
 if len(TT)>100000: TT.clear()
 TT[k]=(d,bv,fl,bm);return bv
def best(b,t):
 global N
 ms=gen(b,t)
 if len(ms)==1: return "".join(NM[i] for i in ms[0])
 bm=ms[0];N=0
 for d in (2,4,6,8,10):
  try:
   bv=-10**9;cm=bm
   for m in od(ms,b,t):
    v=-sr(ap(b,m),d-1,-10**9,10**9,-t)
    if v>bv: bv,cm=v,m
   bm=cm
  except AB: break
 return "".join(NM[i] for i in bm)
def post(p,dy):
 q=urllib.request.Request(U+p,data=json.dumps(dy).encode(),headers={"Content-Type":"application/json"})
 with urllib.request.urlopen(q) as r: return json.load(r)
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g.get("status")=="done": break
  while g.get("status")=="your_move":
   ps=g["position"].split();b=[{"b":1,"B":2,"w":-1,"W":-2}.get(c,0) for c in ps[0]];t=1 if ps[1]=="b" else -1
   lg=g.get("legal_moves") or [];mv=best(b,t)
   if mv not in lg: mv=lg[0]
   try: g=post("/move",{"game":g["game"],"move":mv})
   except Exception: g=post("/move",{"game":g["game"],"move":lg[0]})
  print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
