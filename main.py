import bisect,os
f=os.listdir('/input')[0]
g=map(int,open('/input/'+f).read().split())
h=open('/output/'+f[:-2]+'out','w')
for _ in[0]*next(g):
 p=[]
 for _ in[0]*next(g):
  v=next(g);k=bisect.bisect_left(p,v);p[k:k+1]=v,
 print(len(p),file=h)