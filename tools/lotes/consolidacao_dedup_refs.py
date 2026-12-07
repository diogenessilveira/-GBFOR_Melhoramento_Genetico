import csv,collections,re
P='/mnt/project-files/gbfor/02_bancos/referencias_recomendadas.csv'
r=list(csv.reader(open(P,encoding='utf-8-sig'),delimiter=';'))
h,rows=r[0],r[1:]
key=lambda x:(re.split('[,;]',x[0])[0].strip().lower(),x[1],re.sub('[^a-z]','',x[2].lower())[:25])
g=collections.OrderedDict()
for x in rows: g.setdefault(key(x),[]).append(x)
out=[];log=[]
for k,v in g.items():
    if len(v)==1: out.append(v[0]); continue
    base=max(v,key=lambda x:(len(x[0]),len(x[3])))[:]
    base[0]=max((x[0] for x in v),key=len); base[3]=max((x[3] for x in v),key=len)
    base[2]=max((x[2] for x in v),key=len)
    th=[];[th.append(t) for x in v for t in x[4].split(';') if t and t not in th]; base[4]=';'.join(th)
    js=[];[js.append(x[5]) for x in v if x[5] not in js]; base[5]=' | '.join(js)
    base[6]='Recomendada; NÃO está no acervo (conferido na consolidação, 2026-12-07); conferir DOI antes de citar'
    out.append(base); log.append(f'{k[0].title()} {k[1]}: {len(v)} linhas → 1')
assert all(len(x)==len(h) for x in out)
with open(P,'w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';'); w.writerow(h); w.writerows(out)
print(len(rows),'→',len(out)); print('\n'.join(log))
