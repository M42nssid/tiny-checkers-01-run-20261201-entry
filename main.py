import json,os,sys,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with R.urlopen(q) as r:return json.load(r)
J=[];H=[];W=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;t=[];h=[];w=[]
 for dr in(-1,1):
  for df in(-1,1):
   a=l=-1
   x=f+df;y=r+dr
   if 0<=x<8 and 0<=y<8:
    a=y*4+(x//2 if y%2==0 else (x-1)//2)
    x+=df;y+=dr
    if 0<=x<8 and 0<=y<8:l=y*4+(x//2 if y%2==0 else (x-1)//2)
   t.append((a,l));(w if dr<0 else h).append((a,l))
 J.append(t);H.append(h);W.append(w)
def nm(i):return chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)
def cap(B,i,p,path,caps):
 r=[]
 for a,l in (J[i] if abs(p)==2 else H[i] if p>0 else W[i]):
  if a>=0 and l>=0 and B[a]*p<0 and B[l]==0:
   B[i]=0;B[l]=p;v=B[a];B[a]=0
   if abs(p)==1 and l//4==(7 if p>0 else 0):r.append((path+(l,),caps+(a,)))
   else:
    q=cap(B,l,p,path+(l,),caps+(a,));r+=q or[(path+(l,),caps+(a,))]
   B[i]=p;B[l]=0;B[a]=v
 return r
def gen(B,s):
 c=[]
 for i,p in enumerate(B):
  if p*s>0:c+=cap(B,i,p,(i,),())
 if c:return c
 m=[]
 for i,p in enumerate(B):
  if p*s>0:
   for a,l in (J[i] if abs(p)==2 else H[i] if p>0 else W[i]):
    if a>=0 and B[a]==0:m.append(((i,a),()))
 return m
def ap(B,mv):
 p=B[mv[0][0]]
 for c in mv[1]:B[c]=0
 B[mv[0][0]]=0;q=mv[0][-1]
 if abs(p)==1 and q//4==(7 if p>0 else 0):p*=2
 B[q]=p
def ev(B):
 t=0
 for i,p in enumerate(B):
  if p:
   r=i//4;f=(i%4)*2+r%2
   if abs(p)==1:v=100+6*(r if p>0 else 7-r)+(6 if (p>0 and r==0) or (p<0 and r==7) else 0)
   else:v=180+2*(3-abs(f-3)-abs(r-3))
   t+=v if p>0 else -v
 return t
N=0;LIM=12000;TT={};KL={};HH={}
class X(Exception):pass
def qs(B,s,a,b,q):
 ms=gen(B,s)
 if not ms:return -10000+q
 st=s*ev(B)
 if st>=b:return b
 if st>a:a=st
 if q>14:return a
 for mv in ms:
  if not mv[1]:continue
  C=B[:];ap(C,mv)
  x=-qs(C,-s,-b,-a,q+1)
  if x>=b:return b
  if x>a:a=x
 return a
def key(mv,B,pl=0):
 v=0
 for c in mv[1]:v+=180 if abs(B[c])==2 else 100
 if mv[0][-1]//4 in(0,7):v+=40
 if KL.get(pl)==mv[0]:v+=500
 return -(v+HH.get(mv[0][:2],0))
def sr(B,s,d,a,b,pl):
 global N;N+=1
 if N>LIM:raise X
 ms=gen(B,s)
 if not ms:return -10000+pl
 if d<=0:return qs(B,s,a,b,pl)
 k=(tuple(B),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:b=min(b,e[1])
  if a>=b:return e[1]
 ms.sort(key=lambda m:key(m,B,pl)) if len(ms)>1 else None
 if e and len(e)>3 and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 o=a;bt=-10**9;bm=ms[0]
 for mv in ms:
  C=B[:];ap(C,mv)
  x=-sr(C,-s,d-1,-b,-a,pl+1)
  if x>bt:bt=x;bm=mv
  if x>a:a=x
  if a>=b:
   if not mv[1]:KL[pl]=mv[0];HH[mv[0][:2]]=HH.get(mv[0][:2],0)+d*d
   break
 TT[k]=(d,bt,0 if o<bt<b else 1 if bt>=b else 2,bm)
 return bt
def best(B,s):
 ms=gen(B,s)
 if len(ms)==1:return ms[0]
 global N,LIM;n=sum(1 for p in B if p);LIM=11000 if n>=20 else 27000 if n<12 else 16000
 N=0;bm=ms[0];pv=0
 try:
  for d in(3,5,7,9,11,13):
   ms.sort(key=lambda m:key(m,B)) if len(ms)>1 else None
   if bm in ms:ms.remove(bm);ms.insert(0,bm)
   a=pv-120 if d>3 else -10**9;b=pv+120 if d>3 else 10**9
   for t in range(2):
    bb=ms[0]
    for mv in ms:
     C=B[:];ap(C,mv)
     x=-sr(C,-s,d-1,-b,-a,1)
     if x>a:a=x;bb=mv
     if a>=b:break
    if a>pv-120 and a<pv+120 or d==3:break
    a=-10**9;b=10**9
   pv=a;bm=bb
 except X:pass
 return bm
def parse(pos):
 t=pos.split();B=[0]*32
 for i,ch in enumerate(t[0]):B[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 return B,1 if t[1]=="b" else -1
if __name__=="__main__":
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   B,s=parse(g["position"])
   mv=best(B,s)
   g=P("/move",{"game":g["game"],"move":"".join(nm(i) for i in mv[0])})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
