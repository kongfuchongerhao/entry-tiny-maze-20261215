import os,glob
from collections import deque as D
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=sorted(glob.glob(I+'/*.in'))[0];g=[l.rstrip('\n') for l in open(f) if l.strip()]
if g[0].replace(' ','').isdigit():g=g[1:]
s=[(x,y)for y,r in enumerate(g)for x,c in enumerate(r)if c=='S'][0]
q=D([s]);d={s:0};a=-1
while q:
 x,y=q.popleft()
 if g[y][x]=='G':a=d[x,y];break
 for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
  n=x+dx,y+dy
  if 0<=n[1]<len(g)and 0<=n[0]<len(g[n[1]])and g[n[1]][n[0]]!='#'and n not in d:d[n]=d[x,y]+1;q.append(n)
os.makedirs(O,exist_ok=True)
open(O+'/'+f.split('/')[-1][:-3]+'.out','w').write(str(a)+'\n')
