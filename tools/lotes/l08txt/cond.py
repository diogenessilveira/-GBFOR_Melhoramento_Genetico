import sys
f,a,b,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
c=open(f).read()
for p in c[a:b].split('\n\n'):
    p=' '.join(p.split())
    if len(p)>2: print(p[:n])
