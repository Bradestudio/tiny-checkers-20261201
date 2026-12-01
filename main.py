import json,os,sys,http.client as H
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
h,p=E[7:].split(":");c=H.HTTPConnection(h,int(p))
F="abcdefgh";S=[];P=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);S.append(F[f]+str(r+1));a=[];b=[]
 for d,(x,y) in enumerate(((-1,-1),(-1,1),(1,-1),(1,1))):
  r2,f2=r+x,f+y
  if 0<=r2<8 and 0<=f2<8:
   j=r2*4+(f2-(r2&1))//2;a.append((d,j))
   r3,f3=r+2*x,f+2*y
   if 0<=r3<8 and 0<=f3<8:b.append((d,j,r3*4+(f3-(r3&1))//2))
 P.append(tuple(a));J.append(tuple(b))
T=[[0]*32 for _ in range(5)]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);v=2*(min(f,7-f)+min(r,7-r))
 T[3][i]=100+5*r;T[4][i]=250+v;T[1][31-i]=-100-5*r;T[0][31-i]=-250-v
N=[0];B=[16000];TT={};KL=[[0,0] for _ in range(64)]
class A(Exception):pass
def D(p,s):return(0,1,2,3) if p*p==4 else (2,3) if s>0 else (0,1)
def jp(b,i,p,s,h,t):
 o=[];Q=D(p,s)
 for d,j,k in J[i]:
  if d in Q and b[j]*s<0 and not b[k]:
   q=b[j];b[j]=0;b[i]=0;b[k]=p
   if p*p==1 and k//4==(7 if s>0 else 0):o.append((h+(k,),t+(j,)))
   else:
    z=jp(b,k,p,s,h+(k,),t+(j,))
    o+=z if z else [(h+(k,),t+(j,))]
   b[j]=q;b[i]=p;b[k]=0
 return o
def gc(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:o+=jp(b,i,p,s,(i,),())
 return o
def gn(b,s):
 o=gc(b,s)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   Q=D(p,s)
   for d,j in P[i]:
    if d in Q and not b[j]:o.append(((i,j),()))
 return o
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p:s+=T[p+2][i];n+=1
 return s+s*(24-n)//64
def ap(b,m):
 h,t=m;p=b[h[0]];b[h[0]]=0;v=[]
 for j in t:v.append(b[j]);b[j]=0
 w=h[-1];n=p*p==1 and w//4==(7 if p>0 else 0)
 b[w]=(2 if p>0 else -2) if n else p
 return p,v,n
def un(b,m,z):
 h,t=m;p,v,n=z;b[h[-1]]=0;b[h[0]]=p
 for j,x in zip(t,v):b[j]=x
def qs(b,s,a,e,y):
 N[0]+=1
 if N[0]>B[0]:raise A
 w=s*ev(b)
 if w>=e:return e
 if w>a:a=w
 z=gc(b,s)
 if not z:return a
 z.sort(key=lambda m:-sum(250 if abs(b[j])==2 else 100 for j in m[1]))
 for m in z:
  k=ap(b,m)
  try:v=-qs(b,-s,-e,-a,y+1)
  finally:un(b,m,k)
  if v>=e:return e
  if v>a:a=v
 return a
def sc(b,s,d,a,e,y):
 N[0]+=1
 if N[0]>B[0]:raise A
 if d<=0:return qs(b,s,a,e,y)
 k=(tuple(b),s);n=TT.get(k);t=None
 if n and n[0]>=d:
  f,v,m=n[1],n[2],n[3]
  if f==0:return v
  if f==1 and v>=e:return v
  if f==2 and v<=a:return v
  t=m
 M=gn(b,s)
 if not M:return -100000+y
 K=KL[y] if y<64 else (0,0)
 o=[]
 for m in M:
  v=10000 if m==t else (1000+100*len(m[1])) if m[1] else (400 if m==K[0] or m==K[1] else (500 if abs(b[m[0][0]])==1 and m[0][-1]//4==(7 if s>0 else 0) else 0))
  o.append((-v,m))
 o.sort(key=lambda x:x[0])
 g=-10**9;gM=None;q=a;z2=0
 for _,m in o:
  z=ap(b,m)
  try:
   if z2:v=-sc(b,-s,d-1,-a-1,-a,y+1)
   else:v=-sc(b,-s,d-1,-e,-a,y+1)
   if z2 and v>a:v=-sc(b,-s,d-1,-e,-a,y+1)
  finally:un(b,m,z)
  z2=1
  if v>g:g=v;gM=m
  if v>a:a=v
  if a>=e:
   if not m[1] and y<64 and m!=K[0]:KL[y][1]=KL[y][0];KL[y][0]=m
   break
 f=2 if g<=q else (1 if g>=e else 0)
 if len(TT)>300000:TT.clear()
 TT[k]=(d,f,g,gM)
 return g
def rt(b,s):
 M=gn(b,s)
 if len(M)==1:return M[0]
 n=sum(1 for x in b if x)
 B[0]=32000 if n<=10 else 16000
 w=M[0];d=1
 while d<=14:
  N[0]=0
  try:
   o=sorted([(-(1000+100*len(m[1]) if m[1] else 0),m) for m in M],key=lambda x:x[0])
   a=-10**9;x=w
   for _,m in o:
    z=ap(b,m)
    try:v=-sc(b,-s,d-1,-10**9,-a,1)
    finally:un(b,m,z)
    if v>a:a=v;x=m
   w=x;d+=1
  except A:break
 return w
def post(p,y):
 c.request("POST",p,json.dumps(y),{"content-type":"application/json"})
 r=c.getresponse();d=json.loads(r.read())
 if r.status>=400:sys.exit(p+str(r.status))
 return d
M={'b':1,'B':2,'w':-1,'W':-2,'.':0}
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=[M[x] for x in g["position"].split()[0]]
  s=1 if g["position"].split()[1]=="b" else -1
  m=rt(b,s)
  mv=''.join(S[i] for i in m[0])
  try:g=post("/move",{"game":g["game"],"move":mv})
  except SystemExit:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
 print(g["game"],g.get("outcome"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
