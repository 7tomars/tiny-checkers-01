import json,os,sys,urllib.request as r
E=os.environ.get("MAKEFUN_ENV_URL")
S=[-1]*128;J=[-1]*128
for s in range(32):
 a,b=s>>2,((s&3)<<1)|(s>>2&1)
 for d in range(4):
  c=1-(d>1)*2;e=d%2*2-1;f,g=a+c,b+e
  if 0<=f<8 and 0<=g<8:
   S[s*4+d]=f*4+(g>>1);f+=c;g+=e
   if 0<=f<8 and 0<=g<8:J[s*4+d]=f*4+(g>>1)
P=[x-50 for x in map(ord,"1:6:2221377469958<<9=@@<ABBB2221")]
Q=[x-50 for x in map(ord,",25/285/28;58>;55;>85;82/582/52,")]
def jm(o,n,t,s,k,f,g,c,h,y,z):
 v=0
 for d in range(f,g+1):
  w=J[s*4+d];m=S[s*4+d]
  if w<0 or c>>w&1 or not h>>m&1:continue
  v=1;e=y|1<<m
  if not k and(w>=28 if z==0 else w<4):
   u=t|w<<6|e<<11
   if u not in n:n.add(u);o.append(u|1)
  else:jm(o,n,t,w,k,f,g,c&~(1<<m),h&~(1<<m),e,z)
 if not v and y:
  u=t|s<<6|y<<11
  if u not in n:n.add(u);o.append(u)
def gn(B,W,K,d):
 u=B if d==0 else W;h=W if d==0 else B;c=u|h;o=[];n=set();t=[];m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=K>>q&1
  f=0 if k or d==0 else 2;g=3 if k else f+1
  jm(o,n,q<<1,q,k,f,g,c&~l,h,0,d)
  if not o:
   for a in range(f,g+1):
    e=S[q*4+a]
    if e>=0 and not c>>e&1:t.append(q<<1|e<<6|(not k and(e>=28 if d==0 else e<4)))
 return o if o else t
def mk(B,W,K,d,q,v):
 f=v>>1&31;t=v>>6&31;y=v>>11
 if d==0:B=B&~(1<<f)|1<<t;W&=~y
 else:W=W&~(1<<f)|1<<t;B&=~y
 k=K>>f&1;K&=~y&~(1<<f)
 if k or v&1:K|=1<<t
 return B,W,K,d^1,0 if y else q+1
def ev(B,W,K,d):
 a=b=0;pc=B.bit_count()+W.bit_count();w=24-pc
 for X,s,g in(B,1,0),(W,-1,1):
  m=X
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;z=q if g==0 else 31-q
   if K>>q&1:a+=s*130;b+=s*Q[z]
   else:a+=s*100;b+=s*P[z]
 y=a+b+int(a*w/96)+w*2*((B&K).bit_count()-(W&K).bit_count())
 return y if d==0 else-y
M=100000;T={};L=[];N=0;A=0;G=0;R=0
def ng(B,W,K,d,q,e,a,b,p,g):
 global N,A
 N+=1
 if G and N>=G:A=1;return 0
 if q>=40 or g+p>=400:return 0
 y=(B,W,K,d,q);f=T.get(y);t=None
 if f:
  h,i,j,t=f
  if h>=e:
   s=j-(p if j>M-128 else-p if j<-M+128 else 0)
   if i==0 or i==1 and s>=b or i==2 and s<=a:return s
 ms=gn(B,W,K,d)
 if not ms:return-M+p
 c=ms[0]>>11
 if p>=120 or e<=0 and not c:return ev(B,W,K,d)
 if e<0:e=0
 k=L[p]
 ms.sort(key=lambda v:(v>>11).bit_count()*4+((v>>11)&K).bit_count()if c else 3 if v&1 else 2 if v==k[0] else 1 if v==k[1] else 0,reverse=1)
 if t in ms:ms.insert(0,ms.pop(ms.index(t)))
 o=a;u=-M-1;w=ms[0]
 for i,v in enumerate(ms):
  B1,W1,K1,d1,q1=mk(B,W,K,d,q,v);y1=v>>11
  if i:
   rd=e-1-(i>2 and e>2 and not c and not y1 and not v&1)
   s=-ng(B1,W1,K1,d1,q1,rd,-a-1,-a,p+1,g)
   if A:return 0
   if rd<e-1 and s>a:
    s=-ng(B1,W1,K1,d1,q1,e-1,-a-1,-a,p+1,g)
    if A:return 0
   if a<s<b:s=-ng(B1,W1,K1,d1,q1,e-1,-b,-a,p+1,g)
  else:s=-ng(B1,W1,K1,d1,q1,e-1,-b,-a,p+1,g)
  if A:return 0
  if s>u:u=s;w=v
  if s>a:a=s
  if a>=b:
   if not y1 and not v&1 and k[0]!=v:k[1]=k[0];k[0]=v
   break
 T[y]=(e,(u>=b)+2*(u<=o),u+(p if u>M-128 else-p if u<-M+128 else 0),w)
 return u
def sq(n):return(int(n[1])-1)*4+(ord(n[0])-97>>1)
def ky(t):
 p=[t[i:i+2]for i in range(0,len(t),2)];y=0
 for a,b in zip(p,p[1:]):
  c,e=int(a[1]),ord(a[0])-97;f,g=int(b[1]),ord(b[0])-97
  if abs(f-c)==2:y|=1<<((c+f-2)//2*4+(e+g)//4)
 return sq(p[0]),sq(p[-1]),y
def dk(v):return(v>>1&31,v>>6&31,v>>11)
def ch(B,W,K,d,q,g,ts):
 global T,L,N,A,G,R
 if g<R:T={}
 R=g
 ms=gn(B,W,K,d);mp={ky(t):t for t in ts}
 if len(ms)==1:return mp[dk(ms[0])]
 if len(T)>5e5:T={}
 L=[[0,0]for _ in range(130)];N=0;A=0
 pc=B.bit_count()+W.bit_count();bd=int(10000*min(1.4,11/max(pc,8)+.5));y=(B,W,K,d,q)
 for e in range(1,65):
  G=0 if e==1 else bd
  s=ng(B,W,K,d,q,e,-M-1,M+1,0,g)
  if A or s>=M-128:break
 return mp[dk(T[y][3])]
def po(p,b):
 return json.loads(r.urlopen(r.Request(E+p,json.dumps(b).encode(),{"content-type":"application/json"})).read())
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
