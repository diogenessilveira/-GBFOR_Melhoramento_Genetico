"""Gera as visões consolidadas do GBFOR (produtos 4–9) a partir dos bancos CSV.
Uso: python3 -I tools/gerar_visoes.py <raiz_gbfor>
Regenerável: não edite os .md gerados à mão; edite os bancos e rode de novo."""
import csv,sys,collections,re,datetime
R=sys.argv[1].rstrip('/')+'/'
def load(p):
    r=list(csv.reader(open(R+p,encoding='utf-8-sig'),delimiter=';')); return [dict(zip(r[0],x)) for x in r[1:]],r[0]
M,_=load('00_inventario/matriz_bibliografica.csv')
CON,hc=load('02_bancos/conceitos_evidencias.csv')
MET,hm=load('02_bancos/metodos_equacoes.csv')
VIS,hv=load('02_bancos/recursos_visuais.csv')
CAS,hk=load('02_bancos/exemplos_casos.csv')
REF,hr=load('02_bancos/referencias_recomendadas.csv')
TEMAS=collections.OrderedDict([('01','História e fundamentos do melhoramento vegetal'),('02','Genética clássica e molecular'),('03','Genética de populações, evolução e domesticação'),('04','Genética quantitativa e biometria'),('05','Recursos genéticos e bancos de germoplasma'),('06','Sistemas reprodutivos, poliploidia e apomixia'),('07','Métodos clássicos de melhoramento'),('08','Hibridação, heterose e capacidade de combinação'),('09','Experimentação e avaliação de genótipos'),('10','Parâmetros genéticos e ganhos de seleção'),('11','Seleção multicaracteres, índices e ideótipos'),('12','Interação G×A, adaptabilidade e estabilidade'),('13','Modelos mistos, REML e BLUP'),('14','Marcadores moleculares e mapeamento genético'),('15','GWAS, seleção e predição genômica'),('16','Fenotipagem, fenômica e IA'),('17','Biotecnologia e edição gênica'),('18','Estresses bióticos e abióticos'),('19','Melhoramento de plantas forrageiras'),('20','Cultivares, sementes e impacto do melhoramento'),('21','Espécies perenes, florestais e nativas (tema proposto)'),('22','Estratégia e gestão de programas (tema proposto)')])
def tl(s): return [t.strip()[:2] for t in re.split('[;,]',s) if t.strip()[:2].isdigit()]
def cut(s,n=150):
    s=' '.join(s.split()); return s if len(s)<=n else s[:n-1].rstrip()+'…'
def esc(s): return s.replace('|','/')
def first_author(a):
    a=a.split(';')[0].split(',')[0].strip(); return a
DOC={d['ID']:d for d in M}
def lido(d): return d['Status'].startswith('Lido')
def marca(d): return '✓' if d['Status'].startswith('Lido integralmente') else ('◐' if d['Status'].startswith('Lido parcialmente') else '◌')
def short(gid):
    out=[]
    for g in re.findall(r'GBF-\d{3}',gid):
        d=DOC.get(g); out.append(f"{g} ({first_author(d['Autores'])} {d['Ano']})" if d else g)
    return '; '.join(out) or gid
import os
def ficha(g): return f"[{g}](../01_fichas/{g}.md)" if os.path.exists(R+f"01_fichas/{g}.md") else g
hoje=datetime.date.today().isoformat()
TOP=f"> Gerado automaticamente por `tools/gerar_visoes.py` em {hoje} a partir de `00_inventario/` e `02_bancos/`. Não editar à mão.\n"
# ---------- índice temático ----------
L=['# Índice temático do GBFOR (temas 01–22)\n',TOP,
 'Cada tema reúne as obras (★ = tema principal; ✓ = lida integralmente; ◐ = lida parcialmente; ◌ = apenas identificada), os conceitos e evidências (CON), os métodos e equações (MET), os recursos visuais (VIS) e os casos (CAS). Os rótulos são abreviados; o conteúdo completo e a página estão nos bancos.\n',
 '## Cobertura por tema\n','| Tema | Obras (★ principal) | CON | MET | VIS | CAS | CAS forrageiras |','|---|---|---|---|---|---|---|']
cov={}
for t,n in TEMAS.items():
    docs=[d for d in M if t in tl(d['Temas'])]; pri=[d for d in docs if d['Tema_principal'][:2]==t]
    c=[x for x in CON if t in tl(x['Temas'])]; m=[x for x in MET if t in tl(x['Temas'])]
    v=[x for x in VIS if t in tl(x['Temas'])]; k=[x for x in CAS if t in tl(x['Temas'])]
    kf=[x for x in k if x['Forrageiras(S/N)'].strip().upper().startswith('S')]
    cov[t]=(docs,pri,c,m,v,k,kf)
    L.append(f"| [{t} {n}](#t{t}) | {len(docs)} ({len(pri)}) | {len(c)} | {len(m)} | {len(v)} | {len(k)} | {len(kf)} |")
for t,n in TEMAS.items():
    docs,pri,c,m,v,k,kf=cov[t]
    L+=[f'\n<a id="t{t}"></a>\n## {t} — {n}\n','**Obras:** '+('; '.join(f"{ficha(d['ID'])}{'★' if d in pri else ''}{marca(d)} {first_author(d['Autores'])} {d['Ano']}" for d in docs) or '—')]
    if c: L+=['\n**Conceitos e evidências**\n']+[f"- {x['ID_item']} [{x['Tipo(conceito|evidencia|controversia)']}; {x['Natureza(experimental|interpretacao|hipotese|extrapolacao)']}] {esc(cut(x['Enunciado']))} — {short(x['Fonte_ID'])}, p. {x['Pagina']}" for x in c]
    if m: L+=['\n**Métodos e equações**\n']+[f"- {x['ID_metodo']} {esc(x['Nome'])} — {short(x['Fonte_ID'])}, p. {x['Pagina']}" for x in m]
    if v: L+=['\n**Recursos visuais**\n']+[f"- {x['ID_recurso']} {x['Fig/Tab/Eq/Box']} {x['Numero']} ({short(x['Fonte_ID'])}, p. {x['Pagina']}): {esc(cut(x['Descricao'],120))} · uso: {x['Uso(reproduzir|adaptar|referencia_para_autoral)']}" for x in v]
    if k: L+=['\n**Casos**\n']+[f"- {x['ID_caso']}{' 🌾' if x in kf else ''} *{x['Especie']}* — {esc(x['Problema'])}: {esc(cut(x['Resultado_principal (com valores e unidade)'],130))} ({short(x['Fonte_ID'])}, {x['Pagina/Tabela']})" for x in k]
open(R+'03_produtos/indice_tematico.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
# ---------- ensino e palestras (produto 8) ----------
def niv(s): return set(p.strip().split(' ')[0] for p in s.split(';'))
L=['# Matriz de aplicação em aulas e palestras (produto 8)\n',TOP,
 'Organização: tema → nível (G = graduação; PG = pós-graduação; palestra). Em cada nível aparecem os conceitos, os casos e os recursos visuais marcados para aquele uso. O código de uso do recurso visual diz o que é permitido: **RP** reproduzível com atribuição; **RND** reproduzível só sem modificação (CC BY-NC-ND); **RA** apenas referência para figura autoral; **AD** adaptar.\n',
 'Métodos (MET) não têm coluna de nível; eles aparecem como "equações de apoio" em todos os níveis do tema.\n']
UC={'reproduzivel_com_atribuicao':'RP','reproduzivel_sem_modificacao':'RND','referencia_para_autoral':'RA','adaptar':'AD'}
for t,n in TEMAS.items():
    docs,pri,c,m,v,k,kf=cov[t]
    L.append(f'\n## {t} — {n}\n')
    base=[d for d in pri if lido(d)] or [d for d in docs if lido(d)][:6]
    L.append('**Leituras-base:** '+('; '.join(f"{ficha(d['ID'])} {first_author(d['Autores'])} {d['Ano']} ({d['Qualificacao']})" for d in base) or '—'))
    for lv,nome in [('G','Graduação'),('PG','Pós-graduação'),('palestra','Palestras')]:
        cc=[x for x in c if lv in niv(x['Uso_ensino(G|PG|palestra)'])]
        kk=[x for x in k if lv in niv(x['Uso_ensino'])]
        vv=[x for x in v if lv in niv(x['Nivel(G|PG|palestra|artigo|divulgacao)'])]
        if not(cc or kk or vv): continue
        L.append(f'\n### {nome}\n')
        if cc: L.append('- Conceitos/evidências: '+'; '.join(f"{x['ID_item']} {esc(cut(x['Enunciado'],90))}" for x in cc))
        if kk: L.append('- Casos: '+'; '.join(f"{x['ID_caso']}{' 🌾' if x in kf else ''} {x['Especie']} — {esc(x['Problema'])}" for x in kk))
        if vv: L.append('- Visuais: '+'; '.join(f"{x['ID_recurso']} {x['Fig/Tab/Eq/Box']} {x['Numero']} de {re.findall(r'GBF-\d{3}',x['Fonte_ID'])[0] if re.findall(r'GBF-\d{3}',x['Fonte_ID']) else x['Fonte_ID']} [{UC.get(x['Uso(reproduzir|adaptar|referencia_para_autoral)'],'?')}]" for x in vv))
    if m: L.append('- Equações de apoio: '+'; '.join(f"{x['ID_metodo']} {esc(x['Nome'])}" for x in m))
open(R+'03_produtos/aplicacao_aulas_palestras.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
# ---------- artigos (produto 9) ----------
SEC=[('contextualizacao','Contextualização e introdução',('contextualizacao','introducao')),('justificativa','Justificativa e lacunas',('justificativa',)),('metodo','Escolha e defesa de métodos',('metodo',)),('resultado','Comparação de resultados',('resultado',)),('discussao','Discussão e mecanismos',('discussao',))]
L=['# Matriz de aplicação em artigos científicos (produto 9)\n',TOP,
 'Organização: seção do manuscrito → tema. A natureza de cada item vem entre colchetes, para separar evidência experimental de interpretação, hipótese, simulação ou revisão. Use somente após conferir a página na fonte. Controvérsias (⚖) indicam pontos em que a literatura diverge e que pedem discussão explícita.\n']
for key,nome,vals in SEC:
    L.append(f'\n## {nome}\n')
    for t,n in TEMAS.items():
        docs,pri,c,m,v,k,kf=cov[t]
        cc=[x for x in c if set(p.strip() for p in x['Uso_artigo(contextualizacao|justificativa|metodo|discussao)'].split(';'))&set(vals)]
        kk=[x for x in k if set(p.strip() for p in x['Uso_artigo'].split(';'))&set(vals)]
        mm=m if key=='metodo' else []
        if not(cc or kk or mm): continue
        L.append(f'\n### {t} {n}\n')
        L+=[f"- {'⚖ ' if x['Tipo(conceito|evidencia|controversia)']=='controversia' else ''}{x['ID_item']} [{x['Natureza(experimental|interpretacao|hipotese|extrapolacao)']}] {esc(cut(x['Enunciado'],170))} — {short(x['Fonte_ID'])}, p. {x['Pagina']}" for x in cc]
        L+=[f"- {x['ID_caso']}{' 🌾' if x in kf else ''} *{x['Especie']}*: {esc(cut(x['Resultado_principal (com valores e unidade)'],150))} — {short(x['Fonte_ID'])}, {x['Pagina/Tabela']}" for x in kk]
        L+=[f"- {x['ID_metodo']} {esc(x['Nome'])} ({esc(x['Software/pacote']) or 'software não indicado'}) — {short(x['Fonte_ID'])}, p. {x['Pagina']}" for x in mm]
L+=['\n## Controvérsias registradas (todas)\n']+[f"- {x['ID_item']} {esc(cut(x['Enunciado'],220))} — {short(x['Fonte_ID'])}, p. {x['Pagina']} (temas {x['Temas']})" for x in CON if x['Tipo(conceito|evidencia|controversia)']=='controversia']
open(R+'03_produtos/aplicacao_artigos.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
# ---------- recorte forrageiras ----------
FORRE=re.compile(r'forrag|Urochloa|Brachiaria|Panicum|Megathyrsus|Paspalum|Pennisetum|Cenchrus|Stylosanthes|Arachis pintoi|alfafa|Medicago|trevo|Trifolium|Lolium|azevém|Festuca|Dactylis|Cynodon|sorgo forrageiro|pastag|pastejo|Leucaena|Andropogon|capim',re.I)
L=['# Recorte forrageiras: o que a base já oferece\n',TOP,
 'Inclui itens do tema 19 e itens de outros temas cujo texto menciona espécies forrageiras, pastagem ou pastejo (busca por palavras; conferir antes de usar).\n']
docs=[d for d in M if '19' in tl(d['Temas']) or 'FOR' in d['Qualificacao'] or FORRE.search(d['Especie_cultura']+' '+d['Titulo'])]
L+=['## Obras\n']+[f"- {ficha(d['ID'])} {marca(d)} {first_author(d['Autores'])} {d['Ano']}. {esc(cut(d['Titulo'],110))} — {d['Especie_cultura']} (temas {d['Temas']})" for d in docs]
for nome,bank,idf,txt in [('Conceitos e evidências',CON,'ID_item',lambda x:x['Enunciado']+' '+x['Especie/contexto']),('Métodos',MET,'ID_metodo',lambda x:x['Nome']+' '+x['Interpretacao_biologica']+' '+x['Notas']),('Recursos visuais',VIS,'ID_recurso',lambda x:x['Descricao']+' '+x['Conceitos']),('Casos',CAS,'ID_caso',lambda x:x['Especie']+' '+x['Problema'])]:
    sel=[x for x in bank if '19' in tl(x['Temas']) or FORRE.search(txt(x)) or x.get('Forrageiras(S/N)','').upper().startswith('S')]
    L+=[f'\n## {nome} ({len(sel)})\n']+[f"- {x[idf]} {esc(cut(txt(x),160))} — {short(x['Fonte_ID'])}" for x in sel]
open(R+'03_produtos/recorte_forrageiras.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
# ---------- referências complementares por tema ----------
L=['# Referências complementares recomendadas, por tema (produto 10)\n',TOP,
 'Obras citadas nos documentos lidos e ausentes do acervo. Nenhuma foi lida; todas exigem conferência de dados bibliográficos e DOI antes de serem citadas.\n']
for t,n in TEMAS.items():
    rr=[x for x in REF if t in tl(x['Temas'])]
    if rr: L+=[f'\n## {t} — {n} ({len(rr)})\n']+[f"- {esc(x['Autores'])} ({x['Ano']}). {esc(x['Titulo'])}. *{esc(x['Fonte'])}*. — {esc(x['Justificativa'])} [{esc(x['Status'])}]" for x in sorted(rr,key=lambda x:x['Ano'])]
open(R+'03_produtos/referencias_por_tema.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
# cobertura em CSV para o relatório de lacunas
with open(R+'03_produtos/cobertura_tematica.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';'); w.writerow(['Tema','Nome','Obras','Obras_tema_principal','Obras_lidas','CON','MET','VIS','CAS','CAS_forrageiras','Refs_complementares'])
    for t,n in TEMAS.items():
        docs,pri,c,m,v,k,kf=cov[t]; w.writerow([t,n,len(docs),len(pri),sum(lido(d) for d in docs),len(c),len(m),len(v),len(k),len(kf),sum(t in tl(x['Temas']) for x in REF)])
print('ok')
