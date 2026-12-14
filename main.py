import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input')+'/'
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'
f,=os.listdir(i)
a=open(i+f).read().split()[1:]
w=open(o+f[:-2]+'out','w').write
while a:
 R=int(a[0]);C=int(a[1])+1;g='#'.join(a[2:R+2])+'#'*C;a=a[R+2:]
 q=[g.find('S')]
 d=[0]*99999
 for n in q:
  for m in(n+1,n-1,n+C,n-C):
   if g[m]>'#'and not d[m]:d[m]=d[n]+1;q+=m,
 w(str(d[g.find('E')]or-1)+'\n')