import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 q=u.Request(E+p,json.dumps(b).encode())
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as x:raise SystemExit(x)
S=[-1]*128;N=[""]*32;MP=[0]*32;KP=[0]*32
A=[0,0,2,4,7,11,16,0]
for s in range(32):
 r=s>>2;f=(s&3)<<1|(r&1);N[s]=chr(97+f)+str(r+1);m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 MP[s]=m;KP[s]=3*(min(f,7-f)+min(r,7-r))-6
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8 and (f1+r1)&1==0:S[s*4+d]=r1*4+(f1>>1)
B=[1<<i for i in range(32)];C=(15<<28,15);M=10**5
TT={};KL=[[0]*2 for _ in range(256)]
def _jp(st,s,g,f0,l0,o,h,tk,m,cr,ph,pa):
 a=0
 for d in range(f0,l0+1):
  q=S[s*4+d]
  if q<0:continue
  l=S[q*4+d]
  if l<0 or o&B[l] or not h&B[q]:continue
  a=1;t=tk|B[q]
  if not g and cr&B[l]:
   v=st|(l<<5)|1024;m.append((v,t))
   if ph is not None:ph[(v,t)]=pa+[l]
  else:_jp(st,l,g,f0,l0,o^B[q],h^B[q],t,m,cr,ph,pa+[l])
 if not a and tk:
  v=st|(s<<5);m.append((v,tk))
  if ph is not None:ph[(v,tk)]=pa
def G(b,w,k,y,ph=None):
 u=b if y==0 else w;h=w if y==0 else b;o=b|w;a=0 if y==0 else 2;m=[];n=[]
 p=u
 while p:
  l=p&-p;s=l.bit_length()-1;p^=l;g=k&l
  _jp(s,s,g,0 if g else a,3 if g else a+1,o^l,h,0,m,C[y],ph,[s])
  f0=0 if g else a;l0=3 if g else a+1
  for d in range(f0,l0+1):
   t=S[s*4+d]
   if t>=0 and not o&B[t]:n.append((s|(t<<5)|(((C[y]>>t)&1)*(not g)<<10),0))
 return m or n
def V(b,w,k,y):
 a=p=0
 for m,sg in((b,1),(w,-1)):
  while m:
   l=m&-m;s=l.bit_length()-1;m^=l;q=s if sg>0 else 31-s
   if k&l:a+=sg*130;p+=sg*KP[q]
   else:a+=sg*100;p+=sg*MP[q]
 v=a+p+int(a*(24-(b|w).bit_count())/96)
 return v if y==0 else -v
def K(b,w,k,y,v,c):
 f=v&31;t=(v>>5)&31
 nb,nw=((b^B[f])|B[t],w&~c) if y==0 else (b&~c,(w^B[f])|B[t])
 nk=k&~c
 if k&B[f]:nk^=B[f]|B[t]
 elif v>1023:nk|=B[t]
 return nb,nw,nk
def parse(p):
 s,y,q=p.split();b=w=k=0
 for i,ch in enumerate(s):
  z=B[i]
  if ch in"bB":b|=z
  elif ch in"wW":w|=z
  if ch.isupper():k|=z
 return b,w,k,0 if y=="b" else 1,int(q)
def ms(ph,v,c):return "".join(N[x] for x in ph.get((v,c),[v&31,v>>5&31]))
def nx(b,w,k,y,q,pl,d,al,be):
 global N_,L_,A_
 N_+=1
 if L_ and N_>=L_:A_=1;return 0
 if q>=40:return 0
 mv=G(b,w,k,y)
 if not mv:return -M+pl
 if G0+pl>=PC:return 0
 cp=mv[0][1]
 if d<=0 and not cp:return V(b,w,k,y)
 key=(b,w,k,y,q);tt=TT.get(key);tm=-1;tc=0;K_=KL[pl]
 if tt:
  d0,fl,x,v0,c0=tt;tm,tc=v0,c0
  if d0>=d and (fl==1 or fl==2 and x>=be or fl==3 and x<=al):return x
 sc=[]
 for v,c in mv:
  if v==tm and c==tc:x=6000000
  elif c:x=5000000+(c.bit_count()*4+(c&k).bit_count())*2+(v>>10)
  elif v>1023:x=4000000
  elif v==K_[0] and c==K_[1]:x=3000001
  else:x=0
  sc.append((x,v,c))
 sc.sort(key=lambda z:-z[0])
 a0=al;bs=-M-1;bv,bc=sc[0][1],sc[0][2]
 for i,(_,v,c) in enumerate(sc):
  nb,nw,nk=K(b,w,k,y,v,c);nq=0 if c else q+1
  R=i>=3 and not c and v<1024 and d>=3
  z=-nx(nb,nw,nk,y^1,nq,pl+1,d-2 if R else d-1,-al-1 if R else -be,-al)
  if R and not A_ and z>al:z=-nx(nb,nw,nk,y^1,nq,pl+1,d-1,-be,-al)
  if A_:return 0
  if z>bs:bs=z;bv,bc=v,c
  if z>al:al=z
  if al>=be:
   if not c and v<1024:K_[0],K_[1]=v,0
   break
 TT[key]=(d,3 if bs<=a0 else 2 if bs>=be else 1,bs,bv,bc)
 return bs
def rt(b,w,k,y,q,gp,pc,nd):
 global N_,L_,A_,G0,PC
 G0=gp;PC=pc;N_=0;ph={};mv=G(b,w,k,y,ph)
 if len(mv)==1:
  v,c=mv[0];return ms(ph,v,c)
 od=[(0,v,c) for v,c in mv];bs=(od[0][1],od[0][2],0,0)
 for d in range(1,65):
  L_=0 if d==1 else nd;A_=0
  al=-M-1;no=[]
  for _,v,c in od:
   nb,nw,nk=K(b,w,k,y,v,c)
   z=-nx(nb,nw,nk,y^1,0 if c else q+1,1,d-1,-M-1,-al)
   if A_:break
   if z>al:al=z
   no.append((z,v,c))
  if A_:break
  no.sort(key=lambda z:-z[0]);od=no
  bs=(no[0][1],no[0][2],no[0][0],d)
  if bs[2]>=M-128:break
 return ms(ph,bs[0],bs[1])
while (g:=P("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  b,w,k,y,q=parse(g["position"]);p=g["plies"]
  nd=12e3 if p<120 else 6e3 if p<220 else 3e3
  g=P("/move",{"game":g["game"],"move":rt(b,w,k,y,q,p,g["max_plies"],nd)})
