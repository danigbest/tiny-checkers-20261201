import os,json,urllib.request as z
U=os.environ['MAKEFUN_ENV_URL']
def P(p,d):return json.load(z.urlopen(z.Request(U+p,json.dumps(d).encode(),{'Content-Type':'application/json'})))
ST=[tuple((r+d)*4+(f+e-((r+d)&1))//2 if 0<=r+d<8 and 0<=f+e<8 else -1 for d in(1,-1)for e in(1,-1))for r in range(8)for f in range(r&1,8,2)]
PM=[int(c,36)for c in'22223443566578879aa9bccbdeedgggg']
PK=[int(c,36)for c in'24534653467568755786576435643542']
def ev(b,w,k,sd):
 s=0;o=b|w
 for m,g in((b,1),(w,-1)):
  while m:
   i=(m&-m).bit_length()-1;m^=1<<i;j=i if g>0 else 31-i
   s+=g*(100+(70+PK[j]if k>>i&1 else PM[j]))
 if o==k and b.bit_count()==w.bit_count():return 0
 s=s*(48-o.bit_count())//24
 return s*(1-2*sd)
def ap(b,w,k,sd,m):
 s,e=m[0][0],m[0][-1];nk=k&~m[1];x=1<<s|1<<e
 if sd==0:b^=x;w&=~m[1]
 else:w^=x;b&=~m[1]
 if k>>s&1:nk^=x
 elif e//4==7-7*sd:nk|=1<<e
 return b,w,nk
def cp(b,w,k,sd,pa,cm,va,out):
 s=pa[-1];fo=w if sd==0 else b;oc=b|w;g=(k>>s)&1;f=0
 for d in range(4):
  if not g and d//2!=sd:continue
  m=ST[s][d];l=ST[m][d] if m>=0 else -1
  if m<0 or l<0 or fo>>m&1==0 or oc>>l&1:continue
  f=1;v=va+100+70*(k>>m&1)
  if not g and l//4==7-7*sd:out.append([pa+(l,),cm|1<<m,v,1]);continue
  nb,nw,nk=b,w,k&~(1<<m);x=1<<s|1<<l
  if sd==0:nb^=x;nw&=~(1<<m)
  else:nw^=x;nb&=~(1<<m)
  if g:nk^=x
  cp(nb,nw,nk,sd,pa+(l,),cm|1<<m,v,out)
 if not f and len(pa)>1:out.append([pa,cm,va,0])
def qm(b,w,k,sd):
 ow=b if sd==0 else w;oc=b|w;out=[];m=ow
 while m:
  s=(m&-m).bit_length()-1;m^=1<<s;g=(k>>s)&1
  for d in range(4):
   if not g and d//2!=sd:continue
   t=ST[s][d]
   if t>=0 and oc>>t&1==0:out.append([(s,t),0,0,(not g) and t//4==7-7*sd])
 return out
def gn(b,w,k,sd):
 out=[];ow=b if sd==0 else w;m=ow
 while m:
  s=(m&-m).bit_length()-1;m^=1<<s
  cp(b,w,k,sd,(s,),0,0,out)
 if out:return out,1
 return qm(b,w,k,sd),0
T={};KL=[0]*64;HS={};N=0;LIM=32000;BM=None;I=10**9;E=Exception
def qs(b,w,k,sd,a,be,pl):
 global N
 if (N:=N+1)>LIM:raise E
 ms,cp=gn(b,w,k,sd)
 if not ms:return -10000+pl
 if not cp:return ev(b,w,k,sd)
 ms.sort(key=lambda m:-m[2])
 for m in ms:
  nb,nw,nk=ap(b,w,k,sd,m)
  s=-qs(nb,nw,nk,1-sd,-be,-a,pl+1)
  if s>=be:return s
  if s>a:a=s
 return a
def ng(b,w,k,sd,d,a,be,pl,qc):
 global N,BM
 if (N:=N+1)>LIM:raise E
 if qc>=40:return 0
 y=(b,w,k,sd,qc);t=T.get(y);bm=t[3]if t else 0
 if pl and t and t[0]>=d:
  f,v=t[1],t[2]
  if f==0 or f==1 and v>=be or f==2 and v<=a:return v
 if d<=0:return qs(b,w,k,sd,a,be,pl)
 ms,cp=gn(b,w,k,sd)
 if not ms:return -10000+pl
 if pl and not cp and d<=2:
  s=ev(b,w,k,sd)
  if s+150*d<=a:return s
 kl=KL[pl]
 ms.sort(key=lambda m:-(m[2]*10+(m[0]==bm)*100000+((m[0][0],m[0][-1])==kl)*500+HS.get((m[0][0],m[0][-1]),0)))
 be2=-I;bt=None;a0=a
 for i,m in enumerate(ms):
  nb,nw,nk=ap(b,w,k,sd,m);nq=0 if m[1] else qc+1;q=(m[0][0],m[0][-1])
  R=lambda D,A,B:-ng(nb,nw,nk,1-sd,D,A,B,pl+1,nq)
  if i==0:s=R(d-1,-be,-a)
  elif d>=3 and i>2 and not m[1] and not m[3]:
   s=R(d-2,-a-1,-a)
   if s>a:s=R(d-1,-be,-a)
  else:
   s=R(d-1,-a-1,-a)
   if a<s<be:s=R(d-1,-be,-a)
  if s>be2:be2,bt=s,m;BM=m[0]if pl==0 else BM
  if s>a:a=s
  if a>=be:
   if not m[1]:KL[pl]=q;HS[q]=HS.get(q,0)+d*d
   break
 fl=(be2>=be)+2*(be2<=a0)
 T[y]=(d,fl,be2,bt[0]if bt else 0)
 return be2
def rt(b,w,k,sd,qc):
 global N,T,BM
 T={};N=0;BM=None;pv=0;be=None
 ms,_=gn(b,w,k,sd)
 if not ms:return None
 if len(ms)==1:return ms[0][0]
 for d in range(2,25):
  try:
   u,v=(pv-48,pv+48)if d>=6 else(-I,I)
   s=ng(b,w,k,sd,d,u,v,0,qc)
   if d>=6 and (s<=u or s>=v):
    BM=None;s=ng(b,w,k,sd,d,-I,I,0,qc)
   pv=s;be=BM
  except E:break
 return be
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  p=g['position'].split();B=W=K=0
  for i,c in enumerate(p[0]):
   if c in'bB':B|=1<<i
   elif c in'wW':W|=1<<i
   if c in'BW':K|=1<<i
  sd=p[1]!='b';qc=int(p[2])
  try:mv=rt(B,W,K,sd,qc)
  except:mv=None
  ms=''.join('acegbdfh'[s%8]+str(s//4+1)for s in mv)if mv else''
  L=g['legal_moves']
  ms=ms if ms in L else L[0]if L else''
  if ms:g=P('/move',{'game':g['game'],'move':ms})
  else:g=P('/resign',{'game':g['game']})
