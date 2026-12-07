import json as j,os,sys,urllib.request as u
M=(1<<64)-1;A=0x0101010101010101;H=0x8080808080808080;B=0x0202020202020202;G=0x4040404040404040
NA=M^A;NH=M^H;NAB=M^(A|B);NGH=M^(G|H);R1=0xFFFF;R6=R1<<48
F="abcdefgh";MT=100000;BG=16000;TT={};NN=[0]
PM=tuple(3*(s//8)+(5 if s//8==0 else 0)+(12 if s//8==6 else 0)+(4 if 2<=s%8<=5 and 2<=s//8<=5 else 0)-(2 if s%8 in(0,7) else 0) for s in range(64))
SQ=tuple((i//4)*8+(i%4)*2+((i//4)&1) for i in range(32))
class T(Exception):pass
def ms(m):return "".join(F[s%8]+str(s//8+1) for s in m[0])
def pp(p):
 q=p.split();a=b=c=d=0
 for h,s in zip(q[0],SQ):
  if h=="b":a|=1<<s
  elif h=="B":b|=1<<s
  elif h=="w":c|=1<<s
  elif h=="W":d|=1<<s
 return a,b,c,d,0 if q[1]=="b" else 1,int(q[2])
BD=((7,NAB&~R6),(9,NGH&~R6));WD=((-9,NAB&~R1),(-7,NGH&~R1));KD=BD+WD[::-1]
def jm(s,a,b,c,d,w,k,p,t,o):
 en=(c|d) if w==0 else(a|b);oc=a|b|c|d;ds=KD if k else BD if w==0 else WD;mv=0
 for h,m in ds:
  if not(1<<s)&m:continue
  x=s+h;y=s+2*h
  if(en>>x)&1 and not(oc>>y)&1:
   if not k and(y>=56 if w==0 else y<8):o.append((p+(y,),t+(x,)));mv=1;continue
   jm(y,*ap(a,b,c,d,w,((s,y),(x,))),w,k,p+(y,),t+(x,),o);mv=1
 if not mv and t:o.append((p,t))
def gn(a,b,c,d,w,z=False):
 if w==0:u,v,e,f=a,b,c,d
 else:u,v,e,f=c,d,a,b
 o=[];q=u|v
 while q:
  l=q&-q;s=l.bit_length()-1;q^=l;jm(s,a,b,c,d,w,(v>>s)&1,(s,),(),o)
 if o or z:
  if o:o.sort(key=lambda m:-len(m[1]))
  return o
 oc=a|b|c|d;em=~oc&M;r=[]
 dm=((7,NA),(9,NH)) if w==0 else((-9,NA),(-7,NH))
 dk=((7,NA),(9,NH),(-7,NH),(-9,NA))
 for y,kk in((u,dm),(v,dk)):
  for s,m in kk:
   t=((y&m)<<s)&em if s>0 else((y&m)>>-s)&em
   while t:
    l=t&-t;x=l.bit_length()-1;t^=l;r.append(((x-s,x),()))
 r.sort(key=lambda m:-PM[m[0][1]^(56 if w else 0)]);return r
def ap(a,b,c,d,w,m):
 p,t=m;x,y=p[0],p[-1]
 if w==0:M,K,E,F=a,b,c,d
 else:M,K,E,F=c,d,a,b
 for z in t:
  if(E>>z)&1:E&=~(1<<z)
  else:F&=~(1<<z)
 if(K>>x)&1:K&=~(1<<x);K|=1<<y
 else:
  M&=~(1<<x)
  if(y>=56 if w==0 else y<8):K|=1<<y
  else:M|=1<<y
 return(M,K,E,F) if w==0 else(E,F,M,K)
def ev(a,b,c,d,w):
 s=0
 for q,v,o in((a,100,0),(b,200,0),(c,-100,56),(d,-200,56)):
  while q:
   l=q&-q;s+=v+PM[(l.bit_length()-1)^o];q^=l
 return s if w==0 else -s
def se(a,b,c,d,w,dp,al,be,pl,qu,tp):
 NN[0]+=1
 if NN[0]>BG:raise T
 if qu>=40:return 0
 ao=al;K=(a,b,c,d,w);e=TT.get(K);tm=None
 if e and e[0]>=dp:
  fl,s,tm=e[1],e[2],e[3]
  if fl==0:return s
  if fl==1 and s>=be:return s
  if fl==2 and s<=al:return s
 if dp<=0:
  st=ev(a,b,c,d,w)
  if st>=be:return be
  if st>al:al=st
  if pl>40:return al
 mv=gn(a,b,c,d,w,dp<=0)
 if not mv:return al if dp<=0 else-MT+pl
 if tm is not None:
  try:
   i=mv.index(tm);mv[0],mv[i]=mv[i],mv[0]
  except ValueError:pass
 bs=al if dp<=0 else-MT;bm=None if dp<=0 else mv[0];x=al
 for i,m in enumerate(mv):
  A,B,C,D=ap(a,b,c,d,w,m);nq=0 if m[1] else qu+1
  if i==0:s=-se(A,B,C,D,1-w,dp-1,-be,-x,pl+1,nq,tp+1)
  else:
   s=-se(A,B,C,D,1-w,dp-1,-x-1,-x,pl+1,nq,tp+1)
   if x<s<be:s=-se(A,B,C,D,1-w,dp-1,-be,-x,pl+1,nq,tp+1)
  if s>bs:bs=s;bm=m
  if s>x:x=s
  if x>=be:break
 if len(TT)>300000:TT.clear()
 TT[K]=(dp,2 if bs<=ao else 1 if bs>=be else 0,bs,bm);return bs
def ch(a,b,c,d,w,qu,tp,lg):
 mv=gn(a,b,c,d,w)
 if len(mv)==1:return ms(mv[0])
 if set(map(ms,mv))!=set(lg):return lg[0]
 NN[0]=0;bs=mv[0]
 try:
  for dp in range(2,26,2):
   cu=None;x=-MT
   for m in mv:
    A,B,C,D=ap(a,b,c,d,w,m);nq=0 if m[1] else qu+1
    s=-se(A,B,C,D,1-w,dp-1,-MT,-x,1,nq,tp+1)
    if cu is None or s>cu[0]:cu=(s,m)
    if s>x:x=s
   bs=cu[1]
 except T:pass
 return ms(bs)
def ps(p,by):
 q=u.Request(os.environ["MAKEFUN_ENV_URL"]+p,data=j.dumps(by).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return j.load(r)
 except Exception as z:sys.exit(z)
def mn():
 while True:
  g=ps("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   a,b,c,d,w,qu=pp(g["position"]);mv=ch(a,b,c,d,w,qu,g["plies"],g["legal_moves"]);g=ps("/move",{"game":g["game"],"move":mv})
 print('W',g.get('wins'),'D',g.get('draws'),'L',g.get('losses'),file=sys.stderr)
if __name__=="__main__":mn()
