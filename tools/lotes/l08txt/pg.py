import sys,re
f=sys.argv[1]; c=open(f).read(); cn=' '.join(c.split())
pat=re.compile(sys.argv[2]) # footer pattern with group(1)=page
for q in sys.argv[3:]:
    i=cn.find(q)
    if i<0: print(q,'-> NOT FOUND'); continue
    m=pat.search(cn,i)
    print(q[:50],'-> p.',m.group(1) if m else '?', '|',cn[i:i+160])
