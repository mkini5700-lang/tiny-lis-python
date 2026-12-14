import glob,bisect
f,=glob.glob('/input/*');w=open('/output'+f[6:-2]+'out','w')
for l in[*open(f)][2::2]:
 d=[]
 for x in map(int,l.split()):i=bisect.bisect_left(d,x);d[i:i+1]=x,
 print(len(d),file=w)