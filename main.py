import os,json,urllib.request as q
D=((1,-1),(1,1),(-1,-1),(-1,1));S=[]
for s in range(32):
 r,f=s//4,(s%4)*2+s//4%2;a=[]
 for d,e in D:
  x,y=r+d,f+e;a.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
 S.append(tuple(a))
A=(0,0,2,4,7,11,16,0);P=[];K=[]
for s in range(32):
 r,f=s//4,(s%4)*2+s//4%2;P.append(A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0));K.append(3*(min(f,7-f)+min(r,7-r))-6)
P=tuple(P);K=tuple(K);C=(0xF0000000,15);N=[0];B=12000;T={};H=[0]*2048
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;c=C[s];z=[];v=set()
 def j(a,x,g,d,p,n):
  y=0
  for e in d:
   l=S[x][e];l=S[l][e] if l>=0 else -1
   if l<0 or p>>l&1:continue
   m=S[x][e]
   if not (t&p)>>m&1:continue
   y=1;f=n|1<<m
   if not g and c>>l&1:
    if(a,l,f)not in v:v.add((a,l,f));z.append((a,l,f,1))
   else:j(a,l,g,d,p&~(1<<m),f)
  if not y and n:
   if(a,x,n)not in v:v.add((a,x,n));z.append((a,x,n,0))
 q=u
 while q:
  x=(q&-q).bit_length()-1;q^=1<<x;g=k>>x&1;j(x,x,g,range(4)if g else(0,1)if s==0 else(2,3),o&~(1<<x),0)
 if z:return z
 q=u
 while q:
  x=(q&-q).bit_length()-1;q^=1<<x;g=k>>x&1
  for e in(range(4)if g else(0,1)if s==0 else(2,3)):
   y=S[x][e]
   if y>=0 and not o>>y&1:z.append((x,y,0,not g and c>>y&1))
 return z
def Y(b,w,k,s,m):
 a,c,f,r=m;g=k>>a&1
 if s==0:b=b&~(1<<a)|1<<c;w&=~f
 else:w=w&~(1<<a)|1<<c;b&=~f
 k&=~f
 if g:k=k&~(1<<a)|1<<c
 elif r:k|=1<<c
 return b,w,k
def E(b,w,k,s):
 m=p=0;u=b
 while u:
  x=(u&-u).bit_length()-1;u^=1<<x
  if k>>x&1:m+=130;p+=K[x]
  else:m+=100;p+=P[x]
 u=w
 while u:
  x=(u&-u).bit_length()-1;u^=1<<x;y=31-x
  if k>>x&1:m-=130;p-=K[y]
  else:m-=100;p-=P[y]
 n=(b|w).bit_count();v=m+p+m*(24-n)//96
 return v if s==0 else -v
def X(b,w,k,s,d,a,e,y,u):
 N[0]+=1
 if N[0]>B:raise TimeoutError
 if u>=40:return 0
 v=G(b,w,k,s)
 if not v:return -100000+y
 n=v[0][2]!=0
 if d<=0:
  if not n:return E(b,w,k,s)
  d=0
 key=(b,w,k,s);t=T.get(key);o=None
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=e:return t[1]
  if t[2]==2 and t[1]<=a:return t[1]
  o=(t[3],t[4],t[5])
 def z(m):
  f,c,x,r=m
  if o and(f,c,x)==o:return 600
  if x:return 500+x.bit_count()*10+(x&k).bit_count()*5+r
  if r:return 400
  return H[s*1024+f*32+c]
 v.sort(key=z,reverse=True);g=-10**9;bm=v[0];p=a
 for m in v:
  x,y2,z2=Y(b,w,k,s,m);r=-X(x,y2,z2,s^1,d-1,-e,-p,y+1,0 if m[2] else u+1)
  if r>g:g,bm=r,m
  if g>p:p=g
  if p>=e:
   if not m[2] and not m[3]:H[s*1024+m[0]*32+m[1]]+=d*d+1
   break
 f=2 if g<=a else 1 if g>=e else 0
 if key not in T or T[key][0]<=d:T[key]=(d,g,f,*bm[:3])
 return g
def F(b,w,k,s,r,u):
 N[0]=0;T.clear();H[:]=[0]*2048;z=r[0];e=list(r)
 for d in range(1,25):
  try:
   o=[];a=-10**9
   for x in e:
    p,q,n=Y(b,w,k,s,x);v=-X(p,q,n,s^1,d-1,-10**9,-a,1,0 if x[2] else u+1);o.append((v,x))
    if v>a:a=v
   o.sort(key=lambda t:-t[0]);e=[x for v,x in o];z=e[0]
  except TimeoutError:break
 return z
def V(s):return tuple((int(s[i+1])-1)*4+(ord(s[i])-97)//2 for i in range(0,len(s),2))
U=os.environ.get('MAKEFUN_ENV_URL')
if not U:raise SystemExit
def R(p,d):
 r=q.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'},method='POST')
 try:
  with q.urlopen(r) as z:return json.loads(z.read() or b'{}')
 except Exception:return None
n=0
while 1:
 t=R('/game',{})
 if t is None:
  n+=1
  if n>20:break
  continue
 if t.get('status')=='done':break
 n=0
 while t.get('status')=='your_move':
  p=t['position'].split();b=w=k=0
  for i,ch in enumerate(p[0]):
   if ch!='.':
    if ch in 'bB':b|=1<<i
    else:w|=1<<i
    if ch in 'BW':k|=1<<i
  s=0 if t.get('colour')=='black' else 1;u=int(p[2]);r=[];d2={}
  for m in t.get('legal_moves') or []:
   v=V(m);c=0
   for a,c2 in zip(v,v[1:]):
    if abs(c2-a)>5:c|=1<<S[a][(7,9,-9,-7).index(c2-a)]
   g=k>>v[0]&1;cr=1 if not g and(v[-1]>=28 and s==0 or v[-1]<4 and s==1)else 0;r.append((v[0],v[-1],c,cr));d2[(v[0],v[-1],c)]=m
  if not r:break
  m=F(b,w,k,s,r,u)
  t=R('/move',{'game':t['game'],'move':d2[(m[0],m[1],m[2])]})
  if t is None:break
