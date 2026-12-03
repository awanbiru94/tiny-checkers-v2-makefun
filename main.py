import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception:sys.exit(9)
def F(i):
 r,k=divmod(i,4);return k*2+(r&1),r
def I(f,r):return r*4+f//2 if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
def D(p,up):return[(1,up),(-1,up)] if p in"bw" else[(1,1),(1,-1),(-1,1),(-1,-1)]
O={"b":"bB","w":"wW"};E={"b":"wW","w":"bB"}
def J(b,i,p,pa,ou):
 f,r=F(i);g=0
 for a,c in D(p,1 if p=="b" else -1):
  m=I(f+a,r+c);l=I(f+2*a,r+2*c)
  if l<0 or b[l]!="." or b[m] not in E[p.lower()]:continue
  g=1;n=b[:];n[i]=".";n[m]=".";n[l]=p
  if p in"bw" and F(l)[1] in(0,7):n[l]=p.upper();ou.append(pa+[l])
  else:J(n,l,p,pa+[l],ou)
 if not g and len(pa)>1:ou.append(pa)
def M(b,s):
 c=[]
 for i,p in enumerate(b):
  if p in O[s]:J(b,i,p,[i],c)
 if c:return c
 o=[];up=1 if s=="b" else -1
 for i,p in enumerate(b):
  if p not in O[s]:continue
  f,r=F(i)
  for a,d in D(p,up):
   j=I(f+a,r+d)
   if j>=0 and b[j]==".":o.append([i,j])
 return o
def A(b,m):
 b=b[:];p=b[m[0]];b[m[0]]="."
 for x,y in zip(m,m[1:]):
  fa,ra=F(x);fc,rc=F(y)
  if abs(fc-fa)==2:b[I((fa+fc)//2,(ra+rc)//2)]="."
 if p in"bw" and F(m[-1])[1] in(0,7):p=p.upper()
 b[m[-1]]=p;return b
AV=(0,4,10,18,28,40,56,76);CF=(0,1,3,4,4,3,1,0)
def V(b):
 s=0
 for i,p in enumerate(b):
  if p==".":continue
  f,r=F(i);c=CF[f]
  if p=="b":s+=100+AV[r]+c+(8 if r==0 else 0)
  elif p=="B":s+=300+c+(5 if 2<=r<=5 else 0)
  elif p=="w":s-=100+AV[7-r]+c+(8 if r==7 else 0)
  else:s-=300+c+(5 if 2<=r<=5 else 0)
 return s
def sc(b,x):
 if abs(F(x[1])[0]-F(x[0])[0])!=2:return 0
 fa,ra=F(x[0]);fc,rc=F(x[1]);q=b[I((fa+fc)//2,(ra+rc)//2)]
 return(300 if q in"BW" else 100)+(40 if b[x[0]] in"bw" and F(x[-1])[1] in(0,7) else 0)
N=[0];C=12000;T={};K={}
class X(Exception):pass
def Q(b,s,a,be,pl):
 N[0]+=1
 if N[0]>C:raise X
 m=M(b,s)
 if not m:return-100000+pl
 c=[x for x in m if abs(F(x[1])[0]-F(x[0])[0])==2]
 if not c or pl>24:
  v=V(b);return v if s=="b" else-v
 o="w" if s=="b" else"b";bv=-10**9
 c.sort(key=lambda x:-sc(b,x))
 for x in c:
  v=-Q(A(b,x),o,-be,-a,pl+1)
  if v>bv:bv=v
  if v>a:a=v
  if a>=be:break
 return bv
def S(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>C:raise X
 k=(tuple(b),s,d);t=T.get(k);bm=None
 if t:
  v,fl,bm=t
  if fl==0:return v
  if fl==1:a=max(a,v)
  else:be=min(be,v)
  if a>=be:return v
 m=M(b,s)
 if not m:return-100000+pl
 if d<=0:
  if any(abs(F(x[1])[0]-F(x[0])[0])==2 for x in m):return Q(b,s,a,be,1)
  v=V(b);return v if s=="b" else-v
 o="w" if s=="b" else"b";a0=a;e0=be;bv=-10**9;bb=None
 m.sort(key=lambda x:(x!=bm,tuple(x)!=K.get(pl),-sc(b,x)))
 for x in m:
  v=-S(A(b,x),o,d-1,-be,-a,pl+1)
  if v>bv:bv,bb=v,x
  if v>a:a=v
  if a>=be:K[pl]=tuple(x);break
 if len(T)>200000:T.clear()
 T[k]=(bv,2 if bv<=a0 else 1 if bv>=e0 else 0,bb)
 return bv
def H(p,lg):
 b=list(p.split()[0]);s=p.split()[1]
 ca=[(x,[I(ord(x[i])-97,int(x[i+1])-1) for i in range(0,len(x),2)]) for x in lg]
 ca=[(x,m) for x,m in ca if all(y>=0 for y in m)]
 if not ca:return lg[0]
 if len(ca)==1:return ca[0][0]
 bs=ca[0][0];N[0]=0;d=1
 try:
  while d<=14:
   cs=bs;cv=-10**18
   for x,m in ca:
    v=-S(A(b,m),"w" if s=="b" else"b",d-1,-10**9,10**9,1)
    if v>cv:cs,cv=x,v
   bs=cs;d+=1
 except X:pass
 return bs
while True:
 g=P("/game",{})
 if g.get("status")=="done":break
 P("/move",{"game":g["game"],"move":H(g["position"],g["legal_moves"])})
