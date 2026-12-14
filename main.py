import bisect,glob
f,=glob.glob('/input/*')
w=open('/output'+f[6:-2]+'out','w')
for l in[*open(f)][2::2]:
 d=[]
 for x in map(int,l.split()):j=bisect.bisect_left(d,x);d[j:j+1]=x,
 print(len(d),file=w)