import os, bisect
b=os.listdir('/input')[0]
n=map(int,open('/input/'+b).read().split())
f=open('/output/'+b[:-2]+'out','w')
for v in range(next(n)):
    a=[]
    for v in range(next(n)):
        c=next(n);a[bisect.bisect(a,c-1):bisect.bisect(a,c-1) + 1]=c,
    print(len(a),file=f)