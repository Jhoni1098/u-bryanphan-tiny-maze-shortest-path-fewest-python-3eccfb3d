import os
try:f,=os.listdir('/input');s=open('/input/'+f).read()
except:f=0;s=open(0).read()
a,o=s.split()[1:],''
while a:
 R,C=map(int,a[:2]);w=C+1;g='#'*w+'#'.join(a[2:2+R])+'#'*w;a=a[2+R:]
 q={g.index('S')};e=g.index('E');v,d={0},1
 while q and e not in(q:={p+x for p in q for x in(1,-1,w,-w)if g[p+x]>'#'}-v):v|=q;d+=1
 o+=f'{d if q else-1}\n'
print(o);f and open('/output/'+f[:-2]+'out','w').write(o)