import json,os,sys,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
N=["abcdefgh"[(s%4)*2+(s//4)%2]+str(s//4+1)for s in range(32)]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r,f=s//4,(s%4)*2+(s//4)%2
 for d,(a,b) in enumerate(((-1,-1),(-1,1),(1,-1),(1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8 and y%2==x%2:
   S[s][d]=x*4+(y>>1);x2,y2=r+2*a,f+2*b
   if 0<=x2<8 and 0<=y2<8 and y2%2==x2%2:J[s][d]=x2*4+(y2>>1)
P=[c-49 for c in b"09591110266358847;;8<??;@AAA1110"]
Q=[c-54 for c in b"06936<936<?9<B?99?B<9?<639<63960"]
M=100000;ND=[0];LM=12000;TT={};KL={};HS={}
def E(B,W,K,sd):
 a=c=0;m=B
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b
  if K>>s&1:a+=130;c+=Q[s]
  else:a+=100;c+=P[s]
 m=W
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b
  if K>>s&1:a-=130;c-=Q[31-s]
  else:a-=100;c-=P[31-s]
 n=(B|W).bit_count();v=a+c+int(a*(24-n)/96)
 return v if sd==0 else-v
def j(frm,cur,kg,ds,oc,th,tk,pa,cr,out):
 an=0
 for d in ds:
  l=J[cur][d]
  if l<0 or oc>>l&1:continue
  m=S[cur][d]
  if not th>>m&1:continue
  an=1;nt=tk|1<<m
  if not kg and cr>>l&1:out.append([frm,l,nt,1,pa+N[l]])
  else:j(frm,l,kg,ds,oc&~(1<<m),th&~(1<<m),nt,pa+N[l],cr,out)
 if not an and tk:out.append([frm,cur,tk,0,pa])
def G(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=B|W
 cr=15<<28 if sd==0 else 15;ds=(2,3)if sd==0 else(0,1);out=[];p=us
 while p:
  b=p&-p;s=b.bit_length()-1;p^=b;kg=K>>s&1
  j(s,s,kg,(0,1,2,3)if kg else ds,oc&~(1<<s),th,0,N[s],cr,out)
 if out:return out
 p=us
 while p:
  b=p&-p;s=b.bit_length()-1;p^=b;kg=K>>s&1
  for d in((0,1,2,3)if kg else ds):
   t=S[s][d]
   if t>=0 and not oc>>t&1:out.append([s,t,0,1 if not kg and cr>>t&1 else 0,N[s]+N[t]])
 return out
def Y(B,W,K,sd,mv):
 f,t,c,cr,pa=mv
 if sd==0:W&=~c;B=B&~(1<<f)|(1<<t)
 else:B&=~c;W=W&~(1<<f)|(1<<t)
 kg=K>>f&1;K=K&~(1<<f)&~c
 if kg or cr:K|=1<<t
 return B,W,K
def V(B,W,K,sd,q,gp,d,a,b,pl):
 ND[0]+=1
 if ND[0]>LM:raise StopIteration
 if q>=40 or gp>=400:return 0
 mv=G(B,W,K,sd)
 if not mv:return-M+pl
 cp=mv[0][2]!=0
 if d<=0 and not cp:return E(B,W,K,sd)
 if d<0:d=0
 if pl>110:return E(B,W,K,sd)
 k=(B,W,K,sd,q);e=TT.get(k)
 if e and e[0]>=d:
  s=e[1]
  if e[2]==1:return s
  if e[2]==2 and s>=b:return s
  if e[2]==3 and s<=a:return s
 tt=e[3]if e else None
 def ok(mv):
  f,t,c,cr,pa=mv;s=0
  if tt and(f,t,c)==tt:s+=10000
  if c:s+=100+c.bit_count()*10+(c&K).bit_count()*5
  if cr:s+=50
  kl=KL.get(pl)
  if kl and(f,t,c)==kl[0]:s+=40
  elif kl and len(kl)>1 and(f,t,c)==kl[1]:s+=30
  return s+HS.get((sd,f,t),0)
 mv.sort(key=ok,reverse=True)
 a0=a;bs=-M-1;bm=mv[0]
 for m in mv:
  f,t,c,cr,pa=m
  B2,W2,K2=Y(B,W,K,sd,m)
  s=-V(B2,W2,K2,sd^1,0 if c else q+1,gp+1,d-1,-b,-a,pl+1)
  if s>bs:bs=s;bm=m
  if s>a:a=s
  if a>=b:
   if not c and not cr:
    kl=KL.get(pl,[])
    if not kl or(f,t,c)!=kl[0]:KL[pl]=[(f,t,c)]+kl[:1]
    HS[(sd,f,t)]=HS.get((sd,f,t),0)+d*d
   break
 TT[k]=(d,bs,3 if bs<=a0 else 2 if bs>=b else 1,tuple(bm[:3]))
 return bs
def T(B,W,K,sd,q,gp):
 mv=G(B,W,K,sd)
 if len(mv)==1:return mv[0][4]
 ND[0]=0;TT.clear();KL.clear();HS.clear();best=mv[0]
 for d in range(1,10):
  try:
   a=-M-1;sc=[]
   for m in mv:
    B2,W2,K2=Y(B,W,K,sd,m)
    s=-V(B2,W2,K2,sd^1,0 if m[2]else q+1,gp+1,d-1,-M-1,-a,1)
    sc.append((-s,m))
    if s>a:a=s
   sc.sort();mv=[m for s,m in sc];best=mv[0]
   if sc[0][0]<=-M+90:break
  except StopIteration:break
 return best[4]
def C(pos,legal,gp):
 f=pos.split();B=W=K=0
 for i,ch in enumerate(f[0]):
  if ch=='b':B|=1<<i
  elif ch=='B':B|=1<<i;K|=1<<i
  elif ch=='w':W|=1<<i
  elif ch=='W':W|=1<<i;K|=1<<i
 sd=0 if f[1]=='b'else 1;q=int(f[2])
 try:m=T(B,W,K,sd,q,gp)
 except Exception:return legal[0]
 return m if m in legal else legal[0]
def Z(p,b):
 try:
  with u.urlopen(u.Request(U+p,data=json.dumps(b).encode()))as x:return json.load(x)
 except Exception as e:sys.exit(e)
gp=0
while True:
 g=Z("/game",{})
 if g["status"]=="done":break
 gp=g["plies"]
 while g["status"]=="your_move":
  gp=g["plies"];v=g["legal_moves"]
  mv=v[0]if len(v)==1 else C(g["position"],v,gp)
  g=Z("/move",{"game":g["game"],"move":mv})
  gp=g["plies"]
