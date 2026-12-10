import os
from bisect import*
f=os.listdir('/input')[0]
s=map(int,open('/input/'+f).read().split())
o=''
for _ in[0]*next(s):
 u=[]
 for _ in[0]*next(s):
  y=next(s);u[(k:=bisect_left(u,y)):k+1]=y,
 o+=f'{len(u)}\n'
open('/output/'+f[:-2]+'out','w').write(o)