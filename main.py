import os
from bisect import*
p=os.listdir('/input')[0]
d=map(int,open('/input/'+p).read().split())
o=''
for _ in[0]*next(d):
 a=[]
 for _ in[0]*next(d):
  x=next(d);a[(j:=bisect_left(a,x)):j+1]=x,
 o+=f'{len(a)}\n'
open('/output/'+p[:-2]+'out','w').write(o)