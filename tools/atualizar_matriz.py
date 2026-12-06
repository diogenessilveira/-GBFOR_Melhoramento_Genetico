"""Aplica o registro de leitura (00_inventario/registro_leitura.csv) à matriz bibliográfica
(CSV e XLSX) e recalcula a distribuição temática. Uso: python3 atualizar_matriz.py <pasta gbfor>"""
import csv,sys,collections,openpyxl
B=sys.argv[1].rstrip('/')+'/00_inventario/'
rd=lambda p:list(csv.DictReader(open(p,encoding='utf-8-sig'),delimiter=';'))
reg={r['ID']:r for r in rd(B+'registro_leitura.csv')}
rows=rd(B+'matriz_bibliografica.csv')
for r in rows:
    g=reg.get(r['ID'])
    if not g: continue
    r['Status']='%s (lote %s, %s)'%(g['Status'],g['Lote'],g['Data'])
    if g['Temas']: r['Temas']=g['Temas']; r['Tema_principal']=g['Temas'].split(';')[0]
    if g['Qualificacao']: r['Qualificacao']=g['Qualificacao']
    if g['Licenca']: r['Acesso_aberto']=g['Licenca']
    for k in ('Autores','Fonte','DOI_origem'):
        if g.get(k): r[k]=g[k]
    r['Observacoes']=r['Observacoes'].split(' || Ficha:')[0]+' || Ficha: 01_fichas/%s.md'%r['ID']+(('; '+g['Notas']) if g['Notas'] else '')
with open(B+'matriz_bibliografica.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter=';'); w.writeheader(); w.writerows(rows)
wb=openpyxl.load_workbook(B+'matriz_bibliografica.xlsx')
ws=wb['Matriz']; hdr=[c.value for c in ws[1]]; byid={r['ID']:r for r in rows}
for row in ws.iter_rows(min_row=2):
    r=byid.get(row[0].value)
    if r:
        for c,k in zip(row,hdr): c.value=r[k]
tem=rd(B+'distribuicao_tematica.csv')
tc=collections.Counter(x for r in rows for x in r['Temas'].split(';')); tp=collections.Counter(r['Tema_principal'] for r in rows)
for t in tem:
    k=t['Codigo']; t['Docs_tema_principal']=tp[k]; t['Docs_qualquer_tema']=tc[k]
    t['IDs']=', '.join(r['ID'] for r in rows if k in r['Temas'].split(';'))
with open(B+'distribuicao_tematica.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(tem[0]),delimiter=';'); w.writeheader(); w.writerows(tem)
wt=wb['Temas']; th=[c.value for c in wt[1]]; bt={t['Codigo']:t for t in tem}
for row in wt.iter_rows(min_row=2):
    t=bt.get(str(row[0].value))
    if t:
        for c,k in zip(row,th): c.value=int(t[k]) if k.startswith('Docs') else t[k]
wb.save(B+'matriz_bibliografica.xlsx')
print('atualizados:',sorted(set(reg)&set(byid)))
