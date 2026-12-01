# v2 Elo 1326
import os,json,urllib.request as u
I=999999
c=0
Y={}
L=[-1]*64
H=[[0]*32 for _ in range(32)]
M=[ord(x)-35 for x in "!&&!$))$',,'+00+05506;;6=BB=!&&!"]
G=[ord(x)-45 for x in '*//*,11,.33.05500550.33.,11,*//*']
T=[]
for i in range(32):
 r,f=i//4,2*(i%4)+(i//4&1);w=[];x=[];y=[];z=[]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  g,h=r+d,f+e
  if 0<=g<8 and 0<=h<8:
   j=g*4+h//2;(w if d>0 else x).append(j)
   k,l=r+2*d,f+2*e
   if 0<=k<8 and 0<=l<8:(y if d>0 else z).append((j,k*4+l//2))
 T.append((w,x,y,z))
def tx(p):return ''.join(chr(97+2*(i%4)+(i//4&1))+str(i//4+1)for i in p)
def ps(p):
 B=W=K=0
 for i,v in enumerate(p[:32]):
  if v!='.':
   b=1<<i
   if v in 'bB':B|=b
   else:W|=b
   if v.isupper():K|=b
 return B,W,K,0 if p[33]=='b' else 1,int(p[35:])
def jc(sq,pth,B,W,K,cap,val,out,s,kg):
 foe=W if s==0 else B;occ=B|W;f=0
 for mid,land in (T[sq][2]+T[sq][3] if kg else T[sq][2+s]):
  if (foe>>mid)&1 and not (occ>>land)&1:
   f=1;b0=1<<sq;b1=1<<land;bm=1<<mid;v=170 if (K>>mid)&1 else 100
   B2,W2=((B^b0)|b1,W&~bm) if s==0 else (B&~bm,(W^b0)|b1)
   if not kg and land//4==7-7*s:out.append((pth+(land,),cap|bm,1,val+v))
   else:jc(land,pth+(land,),B2,W2,K&~bm,cap|bm,val+v,out,s,kg)
 if not f and cap:out.append((pth,cap,0,val))
def gn(B,W,K,s,k):
 out=[];own=B if s==0 else W;occ=B|W;m=own
 while m:
  b=m&-m;i=b.bit_length()-1;m^=b;kg=(K>>i)&1
  if k:jc(i,(i,),B,W,K,0,0,out,s,kg)
  else:
   for land in (T[i][0]+T[i][1] if kg else T[i][s]):
    if not (occ>>land)&1:
     crn=1 if not kg and land//4==7-7*s else 0
     out.append(((i,land),0,crn,0))
 return out
def ap(B,W,K,s,q,mv):
 pth,cap,crn,val=mv;b0=1<<pth[0];b1=1<<pth[-1]
 B2,W2=((B^b0)|b1,W&~cap) if s==0 else (B&~cap,(W^b0)|b1)
 K2=K&~b0&~cap
 if crn or (K>>pth[0])&1:K2|=b1
 return B2,W2,K2,1-s,0 if cap else q+1
def ev(B,W,K,s):
 sc=0;n=0
 for X,S in((B,1),(W,-1)):
  x=X
  while x:
   b=x&-x;i=b.bit_length()-1;x^=b;n+=1;j=i if S>0 else 31-i;sc+=S*(170+G[j] if (K>>i)&1 else 100+M[j])
 sc+=sc*(24-n)//16
 return sc if s==0 else -sc
def sr(B,W,K,s,q,dep,a,b,pl):
 global c;c+=1
 if c>32000:raise ValueError
 if q>=40:return 0
 if dep<=0:
  st=ev(B,W,K,s)
  if st>=b:return b
  if st>a:a=st
  mv=gn(B,W,K,s,1)
  if not mv:
   if gn(B,W,K,s,0):return a
   return -99999+pl
  mv.sort(key=lambda m:-m[3])
  for m in mv:
   sc=-sr(*ap(B,W,K,s,q,m),0,-b,-a,pl+1)
   if sc>=b:return b
   if sc>a:a=sc
  return a
 key=(B,W,K,s);e=Y.get(key)
 if e and e[0]>=dep:
  sc=e[1]
  if e[2]==0:return sc
  if e[2]==1 and sc>=b:return sc
  if e[2]==2 and sc<=a:return sc
 mv=gn(B,W,K,s,1)
 if not mv:mv=gn(B,W,K,s,0)
 if not mv:return -99999+pl
 if dep<=2 and not mv[0][1]:
  v=ev(B,W,K,s)
  if v+150*dep<=a:return v
 ao=a;best=-I;bm=None;ttm=e[3] if e else None
 mv.sort(key=lambda m:1<<30 if m==ttm else 1000000+m[3] if m[1] else 900000 if L[pl]==m[0][0]*32+m[0][-1] else H[m[0][0]][m[0][-1]],reverse=True)
 for i,m in enumerate(mv):
  if i==0:sc=-sr(*ap(B,W,K,s,q,m),dep-1,-b,-a,pl+1)
  else:
   sc=-sr(*ap(B,W,K,s,q,m),dep-1,-a-1,-a,pl+1)
   if a<sc<b:sc=-sr(*ap(B,W,K,s,q,m),dep-1,-b,-a,pl+1)
  if sc>best:best=sc;bm=m
  if sc>a:a=sc
  if a>=b:
   if not m[1]:
    f,t=m[0][0],m[0][-1]
    L[pl]=f*32+t
    H[f][t]+=dep*dep
   break
 fl=2 if best<=ao else (1 if best>=b else 0)
 Y[key]=(dep,best,fl,bm)
 return best
def th(B,W,K,s,q,legal):
 global c
 rt=gn(B,W,K,s,1) or gn(B,W,K,s,0)
 if not rt:return legal[0]
 if len(rt)==1:
  t=tx(rt[0][0])
  return t if t in legal else legal[0]
 rt.sort(key=lambda m:-m[3])
 Y.clear();c=0;bm=rt[0];key=(B,W,K,s)
 for dep in range(2,25):
  try:sr(B,W,K,s,q,dep,-I,I,0)
  except ValueError:break
 e=Y.get(key)
 if e:bm=e[3]
 t=tx(bm[0])
 return t if t in legal else legal[0]
U=os.getenv('MAKEFUN_ENV_URL','')
def po(p,d):
 r=u.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(u.urlopen(r))
if __name__=='__main__':
 while 1:
  g=po('/game',{})
  if g['status']=='done':break
  n=g['game']
  while g['status']=='your_move':
   B,W,K,s,q=ps(g['position'])
   g=po('/move',{'game':n,'move':th(B,W,K,s,q,g['legal_moves'])})
