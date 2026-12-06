import json,os,sys,urllib.request,urllib.error
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
D=((1,1),(1,-1),(-1,1),(-1,-1))
N=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r,f=s//4,(s%4)*2+(s//4)%2
 for d,(dr,df) in enumerate(D):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:N[s][d]=a*4+(b-a%2)//2
  a,b=r+2*dr,f+2*df
  if 0<=a<8 and 0<=b<8:J[s][d]=a*4+(b-a%2)//2
M={46:0,98:1,66:2,119:-1,87:-2}
DR={1:(0,1),-1:(2,3),2:(0,1,2,3),-2:(0,1,2,3)}
F="abcdefgh"
TT={}
KL={}
ND=[0]
BG=20000
class A(Exception):pass
def sq(s):return F[(s%4)*2+(s//4)%2]+str(s//4+1)
def ms(p):return "".join(sq(s) for s in p)
def cf(b,s,sd,pa,ca,re):
 p=b[s];mv=0
 for d in DR[p]:
  m=N[s][d];t=J[s][d]
  if m<0 or t<0:continue
  q=b[m]
  if q==0 or (q>0)==(sd>0):continue
  if b[t]:continue
  mv=1;nb=b[:];nb[s]=0;nb[m]=0
  cr=(p==1 and t//4==7) or (p==-1 and t//4==0)
  nb[t]=(2 if p>0 else -2) if cr else p
  if cr:re.append((pa+[t],ca+[m]))
  else:cf(nb,t,sd,pa+[t],ca+[m],re)
 if not mv and len(pa)>1:re.append((pa,ca))
def cp(b,sd):
 re=[]
 for s in range(32):
  p=b[s]
  if p and (p>0)==(sd>0):
   for d in DR[p]:
    m=N[s][d];t=J[s][d]
    if m>=0 and t>=0 and b[m] and (b[m]>0)!=(sd>0) and not b[t]:
     cf(b,s,sd,[s],[],re);break
 return re
def qu(b,sd):
 re=[]
 for s in range(32):
  p=b[s]
  if p and (p>0)==(sd>0):
   for d in DR[p]:
    t=N[s][d]
    if t>=0 and not b[t]:re.append(([s,t],[]))
 return re
def gn(b,sd):
 c=cp(b,sd)
 return c if c else qu(b,sd)
def ap(b,mv):
 pa,ca=mv;nb=b[:];p=nb[pa[0]];nb[pa[0]]=0
 for m in ca:nb[m]=0
 l=pa[-1]
 if p==1 and l//4==7:p=2
 elif p==-1 and l//4==0:p=-2
 nb[l]=p
 return nb
def ev(b,sd):
 s=0
 for i,p in enumerate(b):
  if p:
   r=i//4
   if p==1:v=100+r*4
   elif p==2:v=300
   elif p==-1:v=-100-(7-r)*4
   else:v=-300
   s+=v
 return s if sd>0 else -s
def qs(b,sd,al,be):
 st=ev(b,sd)
 if st>=be:return be
 if st>al:al=st
 mv=cp(b,sd)
 if mv:
  for m in mv:
   sc=-qs(ap(b,m),-sd,-be,-al)
   if sc>=be:return be
   if sc>al:al=sc
  return al
 if not qu(b,sd):return -10000
 return al
def sr(b,sd,dp,al,be):
 ND[0]+=1
 if ND[0]>BG:raise A
 k=(tuple(b),sd);e=TT.get(k);bm=e[3] if e else None
 if e and e[0]>=dp:
  _,s0,f0,_=e
  if f0==0:return s0
  if f0==1:al=max(al,s0)
  else:be=min(be,s0)
  if al>=be:return s0
 mv=gn(b,sd)
 if not mv:return -10000-dp
 if dp==0:return qs(b,sd,al,be)
 a0=al
 kl=KL.get(dp,())
 mv.sort(key=lambda x:(x!=bm,x not in kl,-len(x[1])))
 bs=-10**9;bb=None
 for m in mv:
  sc=-sr(ap(b,m),-sd,dp-1,-be,-al)
  if sc>bs:bs,bb=sc,m
  if sc>al:al=sc
  if al>=be:
   if not m[1]:
    k2=KL.setdefault(dp,[])
    if m not in k2:
     k2.insert(0,m)
     del k2[2:]
   break
 if abs(bs)<9000:
  fl=2 if bs<=a0 else (1 if bs>=be else 0)
  if len(TT)>200000:TT.clear()
  TT[k]=(dp,bs,fl,bb)
 return bs
def best(b,sd):
 mv=gn(b,sd)
 if len(mv)==1:return mv[0]
 ND[0]=0;bs=mv[0]
 try:
  for dp in range(1,13):
   al=-10**9;cb=None
   for m in mv:
    sc=-sr(ap(b,m),-sd,dp-1,-10**9,10**9)
    if sc>al:al=sc;cb=m
   if cb:
    bs=cb;mv.remove(cb);mv.insert(0,cb)
   if al>9000:break
 except A:pass
 return bs
def post(p,bo):
 r=urllib.request.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except urllib.error.HTTPError as e:sys.exit(f"{p} {e.code}")
def main():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   pos=g["position"];b=[M[ord(c)] for c in pos[:32]];sd=1 if pos[33]=="b" else -1
   m=best(b,sd);s=ms(m[0])
   if s not in g["legal_moves"]:s=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":s})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
if __name__=="__main__":main()
