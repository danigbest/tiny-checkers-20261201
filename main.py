import json,os,random,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
N=16000;M=100000;E=1000000;V=170
F="abcdefgh";B=[1<<s for s in range(32)];C=[0xF0000000,15]
H=[int(c,36)-2 for c in"688855536cc8cggafllhnrrlsuuu22200462486248a68ca66ac86a8426842640"]
A=[[-1]*4 for _ in range(32)]
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1);o=r&1
 A[s]=[s+3+o if f and r<7 else -1,s+4+o if f<7 and r<7 else -1,s-5+o if f and r else -1,s-4+o if f<7 and r else -1]
z=random.Random(7);Z=[[z.getrandbits(64)for _ in range(32)]for _ in range(4)];Y=z.getrandbits(64);Q=[z.getrandbits(64)for _ in range(41)]
T={};O=[[0]*32 for _ in range(2)];W=[0]*256;n=0
X=Exception
def P(p,b):
 with u.urlopen(U+p,json.dumps(b).encode())as v:return json.load(v)
def g(s):return chr(97+(s&3)*2+((s>>2)&1))+str((s>>2)+1)
def I(m):
 while m:
  i=m&-m;m^=i;yield i,i.bit_length()-1
def h(b,w,k,s,q):
 v=Y if s else 0;v^=Q[q]
 for j,t in I(b|w):v^=Z[2*(w&j>0)+(k&j>0)][t]
 return v
def j(s,K,a,z,o,t,k,c,C,r,P,O):
 y=0
 for d in range(a,z+1):
  m=A[s][d]
  if m<0:continue
  l=A[m][d]
  if l<0 or o&B[l]:continue
  i=B[m]
  if not t&i:continue
  y=1;w=c|i;v=C|(i if k&i else 0)
  if not K and r&B[l]:O.append((P+(l,),w,v,1,0))
  else:j(l,K,a,z,o&~i,t&~i,k,w,v,r,P+(l,),O)
 if not y and c:O.append((P,c,C,0,1 if K else 0))
def x(b,w,k,s,o):
 v=b if s==0 else w;t=w if s==0 else b;e=b|w;r=C[s];a,z=(0,1)if s==0 else(2,3)
 for i,q in I(v):
  d,c=(0,3)if k&i else(a,z)
  j(q,1 if k&i else 0,d,c,e^i,t,k,0,0,r,(q,),o)
 return len(o)
def F(b,w,k,s,o):
 v=b if s==0 else w;e=b|w;r=C[s];a,z=(0,1)if s==0 else(2,3)
 for i,q in I(v):
  d,c=(0,3)if k&i else(a,z)
  for t in range(d,c+1):
   p=A[q][t]
   if p>=0 and not e&B[p]:o.append(q|p<<5|((1<<75)if k&i else(1<<74)if r&B[p] else 0))
 return len(o)
def K(p):return p[0][0]|p[0][-1]<<5|p[1]<<10|p[2]<<42|p[3]<<74|p[4]<<75
def R(b,w,k,s):
 o=[];x(b,w,k,s,o)
 if o:return [(K(p),"".join(g(v)for v in p[0]))for p in o]
 v=[];F(b,w,k,s,v)
 return [(m,g(m&31)+g(m>>5&31))for m in v]
def a(b,w,k,s,q,h,m):
 f=m&31;t=m>>5&31;c=m>>10&2**32-1;d=m>>42&2**32-1;e=m>>74&1;i=m>>75&1
 x,y=B[f],B[t];h^=Z[s*2+(1 if i else 0)][f]^Z[s*2+(1 if i or e else 0)][t];v=2-s*2
 for J,z in I(c):h^=Z[v+(1 if d&J else 0)][z]
 if s==0:b^=x;b|=y;w&=~c
 else:w^=x;w|=y;b&=~c
 k&=~d
 if i:k^=x;k|=y
 elif e:k|=y
 o=0 if c else q+1;h^=Y^Q[q]^Q[o]
 return b,w,k,o,h
def e(b,w,k,s):
 a=p=0
 for j,t in I(b|w):
  o=-1 if w&j else 1;y=32 if k&j else 0
  a+=o*(V if k&j else 100);p+=o*(H[y+t]if o>0 else H[y+31-t])
 return a+p if s==0 else-a-p
def S(m,t,s,Y):
 u=O[s]
 m.sort(key=lambda v:(1<<30)if v==t else(v>>10&2**32-1).bit_count()*100+(9000 if v==W[Y] else u[v>>5&31]>>4),reverse=True)
def f(b,w,k,q,h,s,d,A,B,Y):
 global n,D
 n+=1
 if n>=N:raise X
 if q>=40:return 0
 G=T.get(h);t=0
 if G and G[0]>=d:
  v,z=G[1],G[2]
  if z==0 or(z==1 and v<=A)or(z==2 and v>=B):return v
  t=G[3]
 o=[]
 if x(b,w,k,s,o):
  m=[K(p)for p in o];c=1
 elif d<=0:
  F(b,w,k,s,o)
  if not o:return -M+Y
  return e(b,w,k,s)
 else:
  m=[];F(b,w,k,s,m);c=0
  if not m:return -M+Y
 if len(m)>1:S(m,t,s,Y)
 g=A;J=0
 for i,p in enumerate(m):
  r=a(b,w,k,s,q,h,p)
  if i==0:v=-f(*r,1-s,d-1,-B,-g,Y+1)
  else:
   v=-f(*r,1-s,d-1,-g-1,-g,Y+1)
   if g<v<B:v=-f(*r,1-s,d-1,-B,-g,Y+1)
  if v>g:g=v;J=p
  if g>=B:break
 if g<=A:z=1
 elif g>=B:z=2
 else:z=0
 if z==2 and not c:O[s][J>>5&31]+=d*d;W[Y]=J
 if len(T)>262144:T.clear()
 T[h]=(d,z,g,J)
 if Y==0:D=J
 return g
def t(b,w,k,s,q,h):
 global n
 r=R(b,w,k,s)
 if len(r)==1:return r[0][1]
 n=0;d=1;e=r[0][1]
 try:
  while d<=24:
   f(b,w,k,q,h,s,d,-E,E,0)
   e=[y for m,y in r if m==D][0]
   d+=1
 except X:pass
 return e
def d(p):
 x=p.split();s=x[0];b=w=k=0
 for i,v in enumerate(s):
  j=B[i];b|=j if v in"bB"else 0;w|=j if v in"wW"else 0;k|=j if v in"BW"else 0
 return b,w,k,x[1]!="b",int(x[2])
def main():
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   try:
    b,w,k,s,q=d(g["position"]);H=h(b,w,k,s,q);v=t(b,w,k,s,q,H)
   except Exception:v=g["legal_moves"][0]
   g=P("/move",{"game":g["game"],"move":v})
if __name__=="__main__":main()
