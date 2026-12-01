import json,os,sys,urllib.request as r,urllib.error as x
E=os.environ.get("MAKEFUN_ENV_URL")
S=[-1]*128;J=[-1]*128
for s in range(32):
 a,b=s>>2,((s&3)<<1)|(s>>2&1)
 for d in range(4):
  c,e=((1,-1),(1,1),(-1,-1),(-1,1))[d];f,g=a+c,b+e
  if 0<=f<8 and 0<=g<8:
   S[s*4+d]=f*4+(g>>1);f+=c;g+=e
   if 0<=f<8 and 0<=g<8:J[s*4+d]=f*4+(g>>1)
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
Q=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
def jm(o,n,t,s,k,f,l,c,h,y,z):
 v=0
 for d in range(f,l+1):
  w=J[s*4+d]
  if w<0 or c>>w&1:continue
  g=S[s*4+d]
  if not h>>g&1:continue
  v=1;e=y|1<<g
  if not k and(w>=28 if z==0 else w<4):
   u=(t,w,e)
   if u not in n:n.add(u);o.append((t,w,e,1))
  else:jm(o,n,t,w,k,f,l,c&~(1<<g),h&~(1<<g),e,z)
 if not v and y:
  u=(t,s,y)
  if u not in n:n.add(u);o.append((t,s,y,0))
def gn(B,W,K,d):
 u=B if d==0 else W;h=W if d==0 else B;c=u|h;o=[];n=set();t=[];m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=K>>q&1
  f=0 if k or d==0 else 2;g=3 if k else f+1
  jm(o,n,q,q,k,f,g,c&~l,h,0,d)
  if not o:
   for a in range(f,g+1):
    e=S[q*4+a]
    if e>=0 and not c>>e&1:t.append((q,e,0,not k and(e>=28 if d==0 else e<4)))
 return o if o else t
def mk(B,W,K,d,q,v):
 f,t,y,c=v
 if d==0:B=B&~(1<<f)|1<<t;W&=~y
 else:W=W&~(1<<f)|1<<t;B&=~y
 k=K>>f&1;K&=~y&~(1<<f)
 if k or c:K|=1<<t
 return B,W,K,d^1,0 if y else q+1
def ev(B,W,K,d):
 a=b=0
 for X,s,g in((B,1,0),(W,-1,1)):
  m=X
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;z=q if g==0 else 31-q
   if K>>q&1:a+=s*130;b+=s*Q[z]
   else:a+=s*100;b+=s*P[z]
 y=a+b+int(a*(24-B.bit_count()-W.bit_count())/96)
 return y if d==0 else-y
M=100000;T={};L=[];N=0;A=0;G=0
def ng(B,W,K,d,q,e,a,b,p,g):
 global N,A
 N+=1
 if G and N>=G:A=1;return 0
 if q>=40:return 0
 if g+p>=400:return 0
 y=B|W<<32|K<<64|d<<96|q<<97;f=T.get(y);t=None
 if f:
  h,i,j,t=f
  if h>=e:
   s=j-(p if j>M-128 else-p if j<-M+128 else 0)
   if i==0 or i==1 and s>=b or i==2 and s<=a:return s
 ms=gn(B,W,K,d)
 if not ms:return-M+p
 c=ms[0][2]!=0
 if p>=120 or e<=0 and not c:return ev(B,W,K,d)
 if e<0:e=0
 k=L[p]
 ms.sort(key=lambda v:9e6 if v==t else 8e6+v[2].bit_count()*4+(v[2]&K).bit_count() if v[2] else 7e6 if v[3] else 6e6+1 if v==k[0] else 6e6 if v==k[1] else 0,reverse=1)
 o=a;u=-M-1;w=ms[0]
 for i,v in enumerate(ms):
  B1,W1,K1,d1,q1=mk(B,W,K,d,q,v)
  if i:
   s=-ng(B1,W1,K1,d1,q1,e-1,-a-1,-a,p+1,g)
   if A:return 0
   if a<s<b:s=-ng(B1,W1,K1,d1,q1,e-1,-b,-a,p+1,g)
  else:s=-ng(B1,W1,K1,d1,q1,e-1,-b,-a,p+1,g)
  if A:return 0
  if s>u:u=s;w=v
  if s>a:a=s
  if a>=b:
   if not v[2] and not v[3] and k[0]!=v:k[1]=k[0];k[0]=v
   break
 T[y]=(e,(u>=b)+2*(u<=o),u+(p if u>M-128 else-p if u<-M+128 else 0),w)
 return u
def sq(n):return(int(n[1])-1)*4+(ord(n[0])-97>>1)
def ky(t):
 p=[t[i:i+2]for i in range(0,len(t),2)];y=0
 for a,b in zip(p,p[1:]):
  c,e=int(a[1]),ord(a[0])-97;f,g=int(b[1]),ord(b[0])-97
  if abs(f-c)==2:y|=1<<(((c+f)//2-1)*4+((e+g)//2>>1))
 return sq(p[0]),sq(p[-1]),y
def ch(B,W,K,d,q,g,ts):
 global T,L,N,A,G
 ms=gn(B,W,K,d);mp={ky(t):t for t in ts}
 if len(ms)==1:return mp[ms[0][:3]]
 T={};L=[[0,0]for _ in range(130)];N=0;A=0
 pc=B.bit_count()+W.bit_count();bd=int(12000*min(1.4,11/max(pc,8)+.5))
 od=[[v,0]for v in ms];bs=od[0]
 for e in range(1,65):
  G=0 if e==1 else bd;a=-M-1
  for o in od:
   s=-ng(*mk(B,W,K,d,q,o[0]),e-1,-M-1,-a,1,g)
   if A:break
   o[1]=s
   if s>a:a=s
  if A:break
  od.sort(key=lambda o:-o[1]);bs=od[0]
  if bs[1]>=M-128:break
 return mp[bs[0][:3]]
def po(p,b):
 h=r.Request(E+p,json.dumps(b).encode(),{"content-type":"application/json"})
 try:
  with r.urlopen(h)as y:return json.load(y)
 except x.HTTPError as e:sys.exit(e.code)
if __name__=="__main__":
 E or sys.exit("no env")
 while 1:
  g=po("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   s,d,q=g["position"].split();B=W=K=0
   for i,c in enumerate(s):
    if c in"bB":B|=1<<i
    elif c in"wW":W|=1<<i
    if c.isupper():K|=1<<i
   g=po("/move",{"game":g["game"],"move":ch(B,W,K,0 if d=="b"else 1,int(q),g["plies"],g["legal_moves"])})
