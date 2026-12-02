import json,os,sys,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
DR=[1,1,-1,-1];DF=[-1,1,-1,1]
ST=[-1]*128;JU=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+DR[d];b=f+DF[d]
  if 0<=a<8 and 0<=b<8:ST[q*4+d]=a*4+(b>>1)
  c=a+DR[d];g=b+DF[d]
  if 0<=c<8 and 0<=g<8:JU[q*4+d]=c*4+(g>>1)
NM=[F[(q&3)*2+(q>>2&1)]+str(q//4+1) for q in range(32)]
CR=[0xF0000000,15];RG=[(0,1),(2,3),(0,3)]
MP=[98,106,103,106,101,101,101,99,101,106,106,103,106,109,109,104,108,113,113,110,115,118,118,113,119,121,121,121,100,100,100,100]
KP=[0,4,6,2,4,8,6,2,4,8,10,6,8,12,10,6,6,10,12,8,6,10,8,4,2,6,8,4,0,4,6,2]
TT={};KIL=[0]*128;Z=[0]*3
def post(p,b):
 try:return json.load(u.urlopen(u.Request(U+p,data=json.dumps(b).encode())))
 except Exception as x:return{"status":"http_error","code":getattr(x,"code",0)}
def parse(p):
 s=p.split();B=W=K=0
 for i,ch in enumerate(s[0]):
  v="bBwW".find(ch)
  if v>=0:
   if v<2:B|=1<<i
   else:W|=1<<i
   if v&1:K|=1<<i
 return B,W,K,0 if s[1]=='b' else 1,int(s[2])
def gen(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=B|W;out=[]
 def jp(fr,sq,kg,oc,th,tk,pa):
  an=False;f0,f1=RG[2 if kg else sd]
  for d in range(f0,f1+1):
   ln=JU[sq*4+d]
   if ln<0 or oc>>ln&1:continue
   md=ST[sq*4+d]
   if not th>>md&1:continue
   an=True;t=tk|1<<md
   if not kg and CR[sd]>>ln&1:out.append((fr|(ln<<5)|(1<<10),t,pa+(ln,)))
   else:jp(fr,ln,kg,oc&~(1<<md),th&~(1<<md),t,pa+(ln,))
  if not an and tk:out.append((fr|(sq<<5),tk,pa))
 p=us
 while p:
  l=p&-p;sq=l.bit_length()-1;p^=l
  jp(sq,sq,K>>sq&1,oc&~l,th,0,(sq,))
 if out:return out
 p=us
 while p:
  l=p&-p;sq=l.bit_length()-1;p^=l
  kg=K>>sq&1;f0,f1=RG[2 if kg else sd]
  for d in range(f0,f1+1):
   t=ST[sq*4+d]
   if t>=0 and not oc>>t&1:out.append((sq|(t<<5)|1024*(not kg and CR[sd]>>t&1),0,(sq,t)))
 return out
def do(B,W,K,sd,m,c,qu):
 x=1<<(m&31);y=1<<(m>>5&31)
 if sd==0:B,W=B^x|y,W&~c
 else:B,W=B&~c,W^x|y
 K&=~c
 if K&x:K=K^x|y
 elif m>>10&1:K|=y
 return B,W,K,1-sd,0 if c else qu+1
def ev(B,W,K,sd):
 s=m=n=0;p=B
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;n+=1
  if K>>q&1:s+=195+KP[q];m+=200
  else:s+=MP[q];m+=100
 p=W
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;n+=1
  if K>>q&1:s-=195+KP[31-q];m-=200
  else:s-=MP[31-q];m-=100
 s+=m*(24-n)//96
 return s if sd==0 else -s
def sr(B,W,K,sd,qu,dp,al,be,pl):
 Z[0]+=1
 if Z[1] and Z[0]>=Z[1]:Z[2]=1;return 0
 if qu>=40:return 0
 mv=gen(B,W,K,sd)
 if not mv:return -100000+pl
 if dp<=0 and not mv[0][1]:return ev(B,W,K,sd)
 if dp<0:dp=0
 ky=B|W<<32|K<<64|sd<<96|qu<<97
 te=TT.get(ky);tm=-1;tc=0
 if te:
  tm=te[3];tc=te[4]
  if te[0]>=dp and (te[2]==1 or te[2]==2 and te[1]>=be or te[2]==3 and te[1]<=al):return te[1]
 mv.sort(key=lambda x:(x[0]==tm and x[1]==tc,x[1].bit_count(),x[0]>>10&1,x[0]==KIL[pl]),reverse=True)
 a0=al;bs=-100001;bm=mv[0][0];bc=mv[0][1]
 for m,c,_ in mv:
  B2,W2,K2,s2,q2=do(B,W,K,sd,m,c,qu)
  s=-sr(B2,W2,K2,s2,q2,dp-1,-be,-al,pl+1)
  if Z[2]:return 0
  if s>bs:bs=s;bm=m;bc=c
  if s>al:al=s
  if al>=be:
   if not c and not m>>10&1 and KIL[pl]!=m:KIL[pl]=m
   break
 fl=1+2*(bs<=a0)+(bs>=be)
 if -99000<bs<99000:TT[ky]=(dp,bs,fl,bm,bc)
 return bs
def think(B,W,K,sd,qu):
 mv=gen(B,W,K,sd)
 if len(mv)==1:return *mv[0],0
 pc=(B|W).bit_count();NB=4500+(24-pc)*300
 if pc<=6 and abs(ev(B,W,K,sd))<40:NB=1500
 mv=[[*x,0] for x in mv];Z[0]=0;best=mv[0];bsc=0
 for d in range(1,65):
  Z[1]=0 if d==1 else NB;Z[2]=0;al=-100001
  for x in mv:
   B2,W2,K2,s2,q2=do(B,W,K,sd,x[0],x[1],qu)
   s=-sr(B2,W2,K2,s2,q2,d-1,-100001,-al,1)
   if Z[2]:break
   x[3]=s
   if s>al:al=s
  if Z[2]:break
  mv.sort(key=lambda x:-x[3]);best=mv[0];bsc=mv[0][3]
  if bsc>99000:break
 return best[0],best[1],best[2],bsc
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 if g.get("status")=="http_error":sys.exit(1)
 while g.get("status")=="your_move":
  B,W,K,sd,qu=parse(g["position"])
  m,c,pa,sc=think(B,W,K,sd,qu)
  mv="".join(NM[q] for q in pa)
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
