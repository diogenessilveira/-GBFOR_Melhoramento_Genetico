import csv
B='/mnt/project-files/gbfor/02_bancos'
F={'CON':'conceitos_evidencias.csv','MET':'metodos_equacoes.csv','VIS':'recursos_visuais.csv','CAS':'exemplos_casos.csv'}
def app(k,rows):
    p=B+'/'+F[k]
    with open(p,encoding='utf-8-sig') as f: hdr=next(csv.reader(f,delimiter=';'))
    ids=set()
    with open(p,encoding='utf-8-sig') as f:
        for r in csv.reader(f,delimiter=';'):
            if r: ids.add(r[0])
    with open(p,'a',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter=';')
        for r in rows:
            assert len(r)==len(hdr),(k,r[0],len(r),len(hdr)); assert r[0] not in ids,r[0]; w.writerow(r)
    print(k,len(rows))
def nxt(k):
    p=B+'/'+F[k]; mx=0
    with open(p,encoding='utf-8-sig') as f:
        for r in csv.reader(f,delimiter=';'):
            if r and '-' in r[0] and r[0].split('-')[1].isdigit(): mx=max(mx,int(r[0].split('-')[1]))
    return mx+1
