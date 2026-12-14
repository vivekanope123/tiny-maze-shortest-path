import os
i=os.environ['MAKEFUN_INPUT_DIR']+'/'
o=os.environ['MAKEFUN_OUTPUT_DIR']+'/'
f,=os.listdir(i)
a=open(i+f).read().split()[1:]
w=open(o+f[:-2]+'out','w')
while a:
 R=int(a.pop(0));C=int(a.pop(0))+1;g='#'.join(a[:R])+'#'*C;a=a[R:]
 q=[g.find('E')]
 d=[0]*99999
 for n in q:
  for m in(n+1,n-1,n+C,n-C):
   if g[m]>'#'and not d[m]:d[m]=d[n]+1;q+=m,
 print(d[g.find('S')]or-1,file=w)