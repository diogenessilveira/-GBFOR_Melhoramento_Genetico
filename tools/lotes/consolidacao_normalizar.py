import csv
B='/mnt/project-files/gbfor/02_bancos/'
def load(fn):
    r=list(csv.reader(open(B+fn,encoding='utf-8-sig'),delimiter=';')); return r[0],r[1:]
def save(fn,h,rows):
    assert all(len(x)==len(h) for x in rows)
    with open(B+fn,'w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,delimiter=';'); w.writerow(h); w.writerows(rows)
NIV={'P':'palestra','D':'divulgacao'}
def normlev(s):
    parts=[p.strip() for p in s.split(';')]
    return ';'.join(NIV.get(p,p) for p in parts)
log=[]
# visuais
h,r=load('recursos_visuais.csv')
for x in r:
    o=x[8]; x[8]=normlev(x[8]); log+= [f'{x[0]} nível {o}→{x[8]}'] if o!=x[8] else []
    u,lic=x[9],x[10]
    if u in('reproduzir','reproduzir_sem_modificacao','reproduzivel_sem_modificacao'):
        if 'ND' in lic: n='reproduzivel_sem_modificacao'
        else:
            n='reproduzivel_com_atribuicao'
            if 'CC BY' not in lic and 'confirm' not in lic.lower(): x[10]=lic+'; licença a confirmar antes de reproduzir'
        if n!=u: log.append(f'{x[0]} uso {u}→{n}'); x[9]=n
save('recursos_visuais.csv',h,r)
for fn,i in [('conceitos_evidencias.csv',8),('exemplos_casos.csv',9)]:
    h,r=load(fn)
    for x in r:
        o=x[i]; x[i]=normlev(x[i]); log+= [f'{x[0]} nível {o}→{x[i]}'] if o!=x[i] else []
    save(fn,h,r)
open('/home/user/cons/normalizacao.log','w').write('\n'.join(log)); print(len(log)); print('\n'.join(log[:8]))
