import os
i,o=[os.getenv('MAKEFUN_'+k+'_DIR','/'+k.lower())+'/'for k in('INPUT','OUTPUT')]
f,=os.listdir(i)
a=open(i+f).read().split();p=1;r=[]
while a[p:]:
 R,C=map(int,a[p:p+2]);C+=1;p+=2
 g='#'*C+'#'.join(a[p:p+R])+'#'*C;p+=R
 q={g.find('S')};e=g.find('E');v=q;d=0
 while q and e not in q:
  q={n+x for n in q for x in(1,-1,C,-C)if g[n+x]!='#'}-v;v|=q;d+=1
 r+=str(d if e in q else-1),
open(o+f[:-2]+'out','w').write('\n'.join(r))
