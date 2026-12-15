from glob import*
f,=glob('/input/*')
a=open(f).read().split()[1:]
o=open('/output'+f[6:-2]+'out','w')
while a:
 R=int(a[0]);w=len(a[2])+1
 g=[*'#'*w+'#'.join(a[2:2+R])+'#'*w];a=a[2+R:]
 s,e=map(g.index,'SE');g[e]='#';q={e};d=0
 while q and s not in q:
  d+=1;q={x+y for x in q for y in(1,-1,w,-w)if g[x+y]!='#'}
  for y in q:g[y]='#'
 print(d if s in q else-1,file=o)
