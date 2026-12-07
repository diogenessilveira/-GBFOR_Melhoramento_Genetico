import csv
B='/mnt/project-files/gbfor/02_bancos'
def app(fn,rows):
    p=B+'/'+fn
    with open(p,encoding='utf-8-sig') as f: hdr=next(csv.reader(f,delimiter=';'))
    with open(p,'a',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter=';')
        for r in rows: assert len(r)==len(hdr),(fn,r[0],len(r),len(hdr)); w.writerow(r)
    return len(rows)
RA='referencia_para_autoral'; RP='reproduzivel_com_atribuicao'
KL='© Kluwer (só referência)'; OUP='© AGA/OUP (só referência)'; BY='CC BY 4.0'; EL='© Elsevier (só referência)'
CELL='© Cell Press/Elsevier (só referência)'; OA='Acesso aberto (SciELO); licença não impressa — confirmar'
V=[
['GBF-008','Figura','1','3','Localização de 10 populações de A. hirtula e 50 de A. barbata na Espanha','diferenciação ecogeográfica; autógamas','03;06','PG',RA,KL,'Redesenhar mapa'],
['GBF-008','Tabela','1','4','Genótipos dúplex × quadriplex em A. barbata (Pgd2, Mdh1, Est1, Pgm1)','heterose fixada; alotetraploidia; quadriplexos heteroalélicos','06;08;03','PG',RA,KL,'Refazer como tabela autoral'],
['GBF-008','Tabela','4','7','Alelos por loco ao longo da domesticação da cevada: silvestre 5,15 → raças locais 2,75 → CCII 1,42–1,58 → cultivares 1,44','gargalo de domesticação; erosão × purificação','03;05','G;PG;P',RA,KL,'Gráfico autoral de barras'],
['GBF-008','Tabela','5','8','Sobrevivência de 163 alelos de 34 raças mexicanas de milho nas 30 linhagens populares e nas 6 de elite, por classe de frequência','alelos raros; gargalo do melhoramento','03;05;08','PG',RA,KL,'Redesenhar'],
['GBF-008','Tabela','6','10','Genótipos de 23 locos de aloenzimas nos híbridos simples Reid × Lancaster (B73, B37, A632, C103, Oh43?, Mo17)','grupos heteróticos; homozigose em locos marcadores','08;14','PG',RA,KL,'Conferir "OW" = Oh43'],
['GBF-003','Figura','1','4','Frequências observadas × esperadas (neutralidade) de plantas resistentes às raças 16, 40, 61 e 72 de R. secalis em CCII, F1–F50','seleção natural sob cultivo; custo da resistência; coevolução','03;05;18','G;PG;P',RA,OUP,'Gráfico autoral esquemático'],
['GBF-003','Tabela','3','5','Famílias de 4 locos (raças 40, 61, 72, 74): SSSS cai de 0,71 para 0,12; RRSR sobe para 0,47','mudança multiloco de frequência','03;18','G;PG',RA,OUP,'Refazer tabela'],
['GBF-003','Tabela','4','5','Resistência múltipla (oídio, mancha-reticular, 4 raças de escaldadura) em 4 gerações de CCII','resistência múltipla; populações evolutivas','18;05','PG',RA,OUP,'Refazer tabela'],
['GBF-026','Figura','1','4','Mapa das regiões primárias de diversidade das principais culturas (inclui alfafa e trevo)','centros de diversidade; Vavilov','05;03','G;PG;P;D',RP,BY,'Reproduzir com atribuição'],
['GBF-026','Figura','2','4','Diagramas circulares das ligações região de origem → consumo de calorias (a: percentil 95; b: matriz completa)','interdependência; uso de culturas estrangeiras','05;20','G;P;D',RP,BY,'Reproduzir com atribuição'],
['GBF-026','Figura','3','5','Mapas de uso de culturas estrangeiras por país: (a) calorias; (b) produção','dependência de germoplasma exótico','05','G;P;D',RP,BY,''],
['GBF-026','Figura','4','6','Tendência 1961–2011 do uso de culturas estrangeiras com faixas de credibilidade de 95%','modelo hierárquico; homogeneização','05;13','PG',RP,BY,''],
['GBF-038','Figura','1a','96','Varredura hard (um haplótipo em LD com o causal) × soft (vários haplótipos) e implicação para GWAS × biparental','varreduras seletivas; LD; mapeamento','03;15;14','PG',RP,BY,'Reproduzir com atribuição'],
['GBF-038','Figura','1b','96','Proporção de V_A explicada por SNPs por frequência alélica sob três cenários demográficos (de Lohmueller)','demografia; arquitetura genética; alelos raros','03;04;15','PG',RP,BY+' (dupla atribuição: Lohmueller)',''],
['GBF-038','Figura','1c','96','Recombinação × persistência de alelos deletérios; complementação na hibridação × expurgo na endogamia','carga genética; heterose; recombinação','03;08','PG',RP,BY,''],
['GBF-043','Tabela','3.3','23','Coleções nucleares e mini-nucleares de 6 milhetos menores (base → subconjunto; critérios; referência)','coleção nuclear; amostragem estratificada','05','G;PG',RA,EL,'Refazer como tabela autoral'],
['GBF-043','Tabela','3.4','27','31 cultivares de milhetos e pseudocereais obtidas por seleção direta de acessos de bancos','uso direto de germoplasma; impacto','05;07;20','G',RA,EL,'Resumir'],
['GBF-043','Figura','3.1','28','Progênies F6 de E. esculenta × E. esculenta; panículas com e sem aristas (fotografia)','segregação transgressiva; duplo propósito','07;19','G',RA,EL,'Fotografia: só referência'],
['GBF-044','Figura','1','4','Esquema de introgressão: GP-I (4–6 anos) × GP-II/III por pré-melhoramento (7–8 anos), barreiras, pontes, AB-QTL, IL, BIL, CSSL, STAIRS, MAAL','pools gênicos; pré-melhoramento; populações especializadas','05;07;14','G;PG;P',RP,BY,'Reproduzir com atribuição'],
['GBF-044','Tabela','1','5','Exemplos de AB-QTL em leguminosas (cruzamento, geração, nº de linhas, marcador, caráter)','AB-QTL; introgressão','14;07','PG',RP,BY,''],
['GBF-044','Tabela','2','8–9','Espécies silvestres de leguminosas × caracteres de interesse (catálogo)','CWR; fontes de resistência e tolerância','05;18','PG',RP,BY,'Consulta'],
['GBF-044','Tabela','3','12','Cultivares de mungo e urd obtidas por introgressão (genealogias)','hibridação interespecífica; impacto','07;20','G;PG',RP,BY,''],
['GBF-035','Figura','1','2','Linha do tempo de marcos tecnológicos do melhoramento','história; sequenciamento','01;15','G;D',RP,BY,''],
['GBF-035','Tabela','2','13','Estudos de predição genômica com modelos G×E em trigo e milho (população, ambientes, marcadores, caracteres)','GS; G×E','15;12','PG',RP,BY,''],
['GBF-035','Figura','4','14','Fluxograma do melhoramento na era do big data (genoma, fenoma, envirotipagem, IA)','predição G×E×M','15;16','G;P',RP,BY,''],
['GBF-056','Figura','4','319','Piramidação por retrocruzamento: (A) escalonado, (B) simultâneo, (C) convergente','piramidação; MABC','07;14','G;PG',RA,EL+'; cópia ResearchGate','Redesenhar'],
['GBF-056','Figura','3','316','Seleção de famílias homozigotas com marcador dominante no MABC','marcador dominante; teste de progênie','14;07','G',RA,EL,'Redesenhar'],
['GBF-056','Tabela','1','323–327','Cultivares lançadas por MAS e piramidação no mundo (arroz, milheto, soja, cevada, tomate, milho, trigo)','MAS; impacto','14;20','G;PG;P',RA,EL,'Resumir'],
['GBF-047','Figura','1','3','Aumentar σ²g: genoma→fenoma, mapeamento por NGS, MAGIC/TILLING/edição, GAB','variância genética; recursos genéticos','10;15;05','G;PG',RP,BY,'Sequência de 4 figuras = aula'],
['GBF-047','Figura','2','7','Aumentar i: tamanho da população, razão de seleção, critérios, alvos e prioridades','intensidade de seleção','10','G;PG',RP,BY,''],
['GBF-047','Figura','3','9','Aumentar h²: fenotipagem, delineamento, tipo de população, análise','herdabilidade; experimentação','10;09','G;PG',RP,BY,''],
['GBF-047','Figura','4','10','Reduzir t: perfil de produto, GS, SB/RGA, testes em TPE','ciclo de melhoramento; speed-GS','10;07;15','G;PG',RP,BY,''],
['GBF-036','Figura','1','690','Produção e área mundial de soja; produtividade de milho, arroz, trigo e soja 1961–2017 (FAO)','ganho de produtividade; área × rendimento','01;20','G;P',RA,CELL,'Refazer com FAOSTAT (contradiz o texto)'],
['GBF-036','Figura','2','691','Adensamento de arroz e trigo semianões e via do GA (sd1, Rht-B1b/DELLA)','Revolução Verde; giberelina','01;02','G;P',RA,CELL,'Redesenhar'],
['GBF-036','Figura','4','693','Ideótipo de soja para alta densidade','ideótipo; arquitetura de planta','11','G;PG;P',RA,CELL,'Redesenhar'],
['GBF-021','Figura','1','117','Seis classes de panícula de aveia por terço (A, B, C) quanto a espiguetas nuas, mistas e com casca','fenotipagem posicional; penetrância','02;09','G;PG',RA,OA,'Redesenhar'],
['GBF-021','Tabela','1','118','Genitor nu: espiguetas e grãos por terço em 2010 × 2011','penetrância incompleta; efeito de ano','02','G',RP,OA,''],
['GBF-021','Tabela','3','121','χ² do modelo de dois genes (3:9:4) em F2 (n = 132)','epistasia; teste de qui-quadrado','02','G;PG',RP,OA,'Exercício pronto (conferido)'],
['GBF-021','Tabela','4','121','χ² com correção de Yates em F3 (25 famílias)','teste de progênie; Yates','02','G',RP,OA,''],
['GBF-018','Tabela','1','495','ANOVA em látice simples 12×12 de 11 caracteres de maracujá (QM, eficiência do látice, CV, médias, LI–LS)','látice; parâmetros genéticos','09;10','G;PG',RP,OA,'Exercício pronto (conferido)'],
['GBF-018','Tabela','2','497','Parâmetros genéticos (σ²g, σ²F, σ²e, h², CI, CVe, CVg, Iv)','herdabilidade; CVg; índice de variação','10','G;PG',RP,OA,'Gabarito do exercício'],
]
VIS=[['VIS-%04d'%(133+i)]+r+[''] for i,r in enumerate(V)]
M=[
['Decaimento da heterozigosidade sob autofecundação',r'H_t=H_0\left(\tfrac12\right)^t;\ \sum_{k=1}^{4}(1/2)^k=15/16','Autofecundação completa; sem seleção','Em autógamas, ~94% da recombinação útil ocorre nas 4 primeiras gerações após o cruzamento; 1/16 de heterozigotos após 4 autofecundações','—','GBF-008; GBF-003','GBF-008 p. 6; GBF-003 p. 3','03;07;06','CAS-0042','Usado no teste de progênie de GBF-003'],
['Resposta à seleção por unidade de tempo',r'R_t=\dfrac{i\,r\,\sigma_g}{t}','Seleção truncada; r = acurácia do critério (r = h só na seleção massal individual)','Ganho cresce com intensidade, acurácia e variância genética e cai com o ciclo; GS e speed breeding atuam sobretudo em r e t','—','GBF-047; GBF-035','GBF-047 p. 7; GBF-035 p. 11','10;15','CAS-0050','GBF-047 afirma erroneamente r = √h² em geral'],
['Modelo bayesiano hierárquico com censura intervalar (uso de culturas estrangeiras)',r'y_{it}\in[U^{min}_{it},U^{max}_{it}];\ y_{it}=\alpha_i+\beta_i t+e_{it};\ (\alpha_i,\beta_i)\sim N_2(\mu,\Sigma)','Priors planos; correlação entre intercepto e inclinação por país; convergência por Gelman–Rubin','Estima tendência global (média das inclinações) preservando a incerteza da métrica','JAGS 3.4 via R (rjags, R2jags)','GBF-026','3','05;13','CAS-0045','Exemplo didático de inclinação aleatória'],
['Conflito intensidade de seleção × tamanho efetivo',r'\Delta F=\dfrac{1}{2N_e};\ i\uparrow\Rightarrow N_e\downarrow','Seleção truncada sobre poucos genitores; população fechada','Maior i aumenta o ganho imediato, mas eleva deriva e perda de alelos raros favoráveis, reduzindo o ganho de longo prazo','—','GBF-038','97','03;10','CAS-0042','Formalização do GBFOR; o texto só enuncia o conflito'],
['Recuperação do genoma recorrente no retrocruzamento',r'\%RPG=\left[1-\left(\tfrac12\right)^{n+1}\right]\times100','Sem seleção de fundo; locos não ligados ao alvo','RC1 = 75%; RC2 = 87,5%; RC3 = 93,75%; RC6 = 99,2%; a variância entre indivíduos justifica a seleção de fundo com marcadores','—','GBF-056; GBF-044','GBF-056 p. 315–316','07;14','CAS-0048','GBF-056 atribui a fórmula a "Allard 1999"'],
['Decomposição multiplicativa da produtividade em componentes',r'Y=\text{plantas/ha}\times\text{nós/planta}\times\text{vagens/nó}\times\text{sementes/vagem}\times\text{massa/semente}','Componentes medidos na mesma unidade; compensação entre componentes','Ideótipos alteram componentes; ganho num componente pode ser anulado por compensação em outro','—','GBF-036','689–691','11;04','CAS-0051','Forma usual; implícita no texto'],
['Teste de qui-quadrado para epistasia recessiva (3:9:4) e correção de Yates',r'\chi^2=\sum\dfrac{(O-E)^2}{E};\ \chi^2_{Y}=\sum\dfrac{(|O-E|-0{,}5)^2}{E}','Classes independentes; E ≥ 5; Yates para 1 g.l.','F2: χ² = 5,08 (4 g.l.; P = 0,28); F3: χ²_Y = 3,13 (1 g.l.; P = 0,08); não rejeitar ≠ confirmar','—','GBF-021','121','02','CAS-0052','Valores conferidos pelo GBFOR'],
['Tamanho mínimo de progênie para detectar um genótipo segregante',r'n=\dfrac{\log\alpha}{\log(1-p)}','Segregação mendeliana; p = frequência da classe a detectar','Com p = 1/4 e α = 0,05, n ≈ 10,4 → 11 plantas por família','—','GBF-021','121','02;09','CAS-0052','Fórmula clássica; o texto só dá o resultado'],
['Parâmetros genéticos entre médias de progênies em látice',r'\hat\sigma^2_g=\dfrac{QMG-QME}{r};\ h^2=\dfrac{\hat\sigma^2_g}{QMG/r};\ CV_g=\dfrac{100\sqrt{\hat\sigma^2_g}}{m};\ I_v=\dfrac{CV_g}{CV_e}','Modelo aleatório; um ambiente (σ²g inclui σ²ga); testemunhas devem ser separadas','Iv ≥ 1 indica situação favorável à seleção; para irmãos completos σ²g ≈ ½σ²A + ¼σ²D','Genes','GBF-018','494–498','10;09','CAS-0053','Todos os valores da Tabela 2 conferidos a partir da Tabela 1'],
['Pseudo-sobredominância por ligação funcional',r'c_1=a_1b_2,\ c_2=a_2b_1;\ \ c_1c_1<c_1c_2>c_2c_2','Dois locos ligados em repulsão comportam-se como um único loco','Heterose aparente sem sobredominância verdadeira; desfeita por recombinação ao longo de gerações','—','GBF-008','6','08;04;03','CAS-0043','Ligar a CON-0025'],
['Métrica de uso de culturas estrangeiras (limites)',r'U^{max}=100\%-\sum_{nativas}c;\ U^{min}=U^{max}-\sum_{n\tilde{a}o\ esp.}c','Regiões primárias atribuídas por literatura; culturas e países multirregionais entram em todas as regiões','México: 51,5% (máx.) e 44,2% (mín.) em calorias','—','GBF-026','3','05','CAS-0045','Conservadora (subestima o uso)'],
]
MET=[['MET-%04d'%(60+i)]+r for i,r in enumerate(M)]
C=[
['conceito','O sistema genético das autógamas combina ~1% de cruzamento (fonte de novidade) com autofecundação (proteção de combinações multilocos favoráveis)','interpretacao','Avena, cevada','GBF-008','1–2; 6','03;06','PG','discussao','Base para preservar combinações elite × elite'],
['evidencia','A adaptação de A. barbata e da cevada foi atribuída principalmente a combinações epistáticas multilocos, não à seleção purificadora','experimental','Avena barbata; cevada; milho','GBF-008','6–10','03;04','PG','discussao','Inferido de 14–26 locos de aloenzimas: extrapolação para o genoma'],
['evidencia','Nas 6 linhagens de elite do milho sobreviveram 100% dos alelos frequentes e apenas 1 de 97 alelos raros das raças mexicanas','experimental','Milho','GBF-008','8','03;05','G;PG','introducao','Aloenzimas; alelos raros de resistência podem ser decisivos (ver GBF-013)'],
['evidencia','Nem todo alelo de resistência é útil: alguns são neutros ou reduzem produtividade e adaptabilidade; o valor de um alelo é melhor medido pela variação de frequência ao longo das gerações','experimental','Cevada × Rhynchosporium secalis','GBF-003','3–5','18;03;05','G;PG','discussao','Pares isogênicos de Suneson; CCII/CCV'],
['interpretacao','Populações em evolução (Composite Crosses) são fontes de resistência mais úteis que a triagem de "imunidade" em grandes coleções estáticas','interpretacao','Cevada','GBF-003','6','05;18','PG;P','discussao','Contexto de um único ambiente (Davis); extrapolação limitada'],
['evidencia','Em média 68,7% do suprimento alimentar e 69,3% da produção dos países vêm de culturas originadas fora de sua região; o uso cresceu de 1961 a 2011','experimental','177 países, FAOSTAT','GBF-026','5–6','05;20','G;PG;P','introducao','Métrica conservadora; não mede dependência de germoplasma atual'],
['conceito','Varreduras hard deixam vales de diversidade fixados no germoplasma elite; varreduras soft preservam diversidade e contribuem para caracteres quantitativos','revisao','Milho (tga1), soja (Dt1)','GBF-038','95–96','03;15','PG','discussao','Recomendação GWAS × biparental é teórica'],
['controversia','"Custo da domesticação": gargalos aumentaram a carga de alelos deletérios; evidências majoritariamente de predição in silico (SIFT, GERP), não de efeitos fenotípicos medidos','revisao','Milho, batata, mandioca','GBF-038','97','03;08','PG','discussao','Associação, não causalidade'],
['conceito','Teoria evolutiva pede populações grandes; a equação do melhorista pede alta intensidade de seleção (menor Ne) — conflito central do melhoramento','interpretacao','Geral','GBF-038','97','03;10','G;PG','discussao','Ver MET-0063'],
['conceito','Coleção nuclear (~10% da coleção-base) e mini-nuclear (~1%) viabilizam avaliação multiambiente precisa e identificação de doadores','revisao','Milhetos menores','GBF-043','23–24','05','G;PG','metodo','Números a conferir nas fontes primárias (Upadhyaya et al.)'],
['conceito','Populações especializadas (AB-QTL, IL, BIL, CSSL, STAIRS) permitem mapear e transferir QTLs de parentes silvestres em fundo elite, reduzindo o arraste de ligação','revisao','Leguminosas de grão; soja; tomate','GBF-044','3–7','14;07;05','PG','metodo',''],
['evidencia','A introgressão a partir de GP-II/III leva 7–8 anos contra 4–6 a partir de GP-I','revisao','Leguminosas','GBF-044','4 (Fig. 1)','05;07','G;PG','introducao','Estimativa esquemática dos autores'],
['conceito','A MAS é eficaz para poucos genes de efeito grande; para caracteres poligênicos, a GS usa todos os marcadores sem teste de significância','revisao','Geral','GBF-035; GBF-056','GBF-035 p. 10; GBF-056 p. 320–321','14;15','G;PG','introducao',''],
['controversia','Afirma-se que a GS reduz a endogamia e preserva a variabilidade; sem controle de parentesco, a GS tende a aumentar a endogamia por unidade de tempo','interpretacao','Geral','GBF-056','322','15;10','PG','discussao','Afirmação do capítulo contestada pelo GBFOR (Jannink 2010; Daetwyler et al. 2007)'],
['conceito','Organizar inovações pelos componentes da equação do melhorista (σ²g, i, h²/r, t) dá um quadro integrador para ensino e planejamento','revisao','Geral','GBF-047','2; 7–10','10;15;09','G;PG','introducao','Atenção: r = h só na seleção massal'],
['evidencia','A herdabilidade não responde linearmente ao número de repetições; aumentar locais é mais eficaz','revisao','Geral','GBF-047','8','09;10;12','G;PG','metodo','Cobb et al. 2019'],
['conceito','A receita de ideótipo de uma espécie não se transfere a outra sem análise dos componentes de produção e da arquitetura reprodutiva (vagens em todos os nós na soja)','interpretacao','Soja × arroz/trigo','GBF-036','689–691','11;01','G;PG;P','discussao','Aplica-se a forrageiras (folha × semente)'],
['evidencia','Genes de desenvolvimento são pleiotrópicos (≥23 locos pleiotrópicos em GWAS de 84 caracteres), o que limita o melhoramento por design racional','experimental','Soja','GBF-036','692','11;15;17','PG','discussao','Fang et al. 2017'],
['evidencia','O caráter aveia nua ajusta-se a dois genes (3:9:4) com penetrância incompleta: o genitor homozigoto produz 1,3–14,3% de grãos com casca conforme ano e posição na panícula','experimental','Aveia branca hexaploide (RS)','GBF-021','118–121','02;19','G;PG','resultado','Viés de sobrevivência (33%) e baixo poder do teste'],
['conceito','O método de fenotipagem (posicional × contagem global) condiciona o modelo genético inferido','interpretacao','Aveia','GBF-021','122','02;09','G;PG','discussao',''],
['controversia','CVe alto não indica controle poligênico, e herdabilidade não indica número de genes — interpretações frequentes em artigos de parâmetros genéticos','interpretacao','Maracujá (exemplo)','GBF-018','496–497','10;09','G;PG','discussao','Crítica do GBFOR ao texto'],
['conceito','Testemunhas devem ser separadas da variância de progênies na ANOVA; incluí-las infla σ²g e h²','interpretacao','Maracujá (exemplo)','GBF-018','495','09;10','G;PG','metodo','Tabela 1 com 143 GL de "progênies"'],
]
CON=[['CON-%04d'%(96+i)]+r for i,r in enumerate(C)]
K=[
['Cevada × Rhynchosporium secalis (Davis, EUA)','Valor de alelos de resistência e coevolução','Composite Crosses II e V sem seleção artificial por 44–56 gerações; frequências observadas × neutras','Resistência à raça 16 chega a 89%; raça 72 permanece rara; F45: 36% das famílias com resistência tripla (nenhum pai); 1,5% de 18.000 acessos USDA resistentes','GBF-003','Fig. 1; Tabelas 3–4; p. 6','03;05;18','N','G;PG','discussao'],
['Milho (raças mexicanas → linhagens)','Perda de alelos no melhoramento','Aloenzimas: 163 alelos de 23 locos em 94 coleções × 30 linhagens × 6 de elite','Alelos frequentes 100% retidos; raros (60%): 2 nas 30 linhagens e 1 nas 6','GBF-008','Tabela 5','03;05','N','G;PG','introducao'],
['Cevada (silvestre → cultivares)','Gargalo de diversidade','Alelos por loco em silvestre, raças locais, CCII, CCXXI e cultivares','5,15 → 2,75 → 1,42–1,68 → 1,44 alelos/loco (28–33% do silvestre)','GBF-008','Tabela 4','03;05','N','G;PG;P','introducao'],
['Global (México como exemplo)','Interdependência de germoplasma','FAOSTAT 2009–2011; regiões primárias de diversidade; métrica com limites','México: 44,2–51,5% das calorias de culturas estrangeiras; Canadá 92,5%; Camboja 19,1%','GBF-026','3; 5','05','N','G;P','introducao'],
['Lentilha (ICARDA)','Pré-melhoramento com silvestres','Introgressão de L. orientalis e L. ervoides','Linhas pré-melhoradas com >40% de vantagem sobre a melhor testemunha e ciclo de 80–100 dias','GBF-044','11','05;07','N','G;PG','discussao'],
['Feijão (ICA Cerinza × G24404 silvestre)','QTLs de silvestre para produtividade','AB-QTL, RC2F3:5, 157 linhas','13 QTLs de altura, produtividade e componentes; QTL de tamanho de semente vindo do silvestre','GBF-044','5 (Tabela 1)','14;05','N','PG','metodo'],
['Arroz (Swarna-Sub1)','Introgressão de tolerância à submersão sem arraste','MABC com 18 marcadores STMS em torno de Sub1','Arraste restrito a 2,3–3,4 Mb em RC3F2','GBF-056','317','14;07;18','N','G;PG','resultado'],
['Milho QPM (opaque2)','Recuperação do genoma recorrente','MABC com 72 SSR','95,75% de RPG em RC2F1','GBF-056','317','14;07','N','G;PG','resultado'],
['Arroz (hst1)','Gene de tolerância salina a cultivar em 2 anos','MutMap (NGS) + melhoramento','Cultivar Kaijin com alelo recessivo hst1','GBF-047','4','15;18','N','G;PG','resultado'],
['Soja (Xinjiang, China)','Ideótipo para alta densidade','Ensaios de super-produtividade com irrigação, adubação pesada e reguladores','>6.000 kg/ha com >270.000 plantas/ha, 80–110 cm, 16–19 entrenós, 2–4 vagens/nó, 100 sementes 21–23 g','GBF-036','690','11','N','G;PG','discussao'],
['Aveia branca (UFRGS, RS)','Herança do grão nu','F2 (132 plantas) e F3 de UFRGS 006131 × UFRGS 01B7114-1; fenotipagem por terço da panícula','Modelo de 2 genes 3:9:4 (χ² = 5,08; P = 0,28); F3 χ²_Y = 3,13 (P = 0,08); expressão incompleta em homozigotos','GBF-021','Tabelas 1–4','02;19','S','G;PG','metodo'],
['Maracujá amarelo (UENF, RJ)','Parâmetros genéticos em seleção recorrente','140 progênies de irmãos completos, látice 12×12, 2 repetições','h² 19,5–71,4%; PT: h² 28%, CVg 12,5%, Iv 0,44; PMF: h² 71%, Iv 1,11','GBF-018','Tabelas 1–2','10;09','N','G;PG','metodo'],
['Echinochloa esculenta (Almora, Índia)','Tipos sem aristas para duplo propósito','Cruzamento intraespecífico PRB 903 × PRJ 1 até F6','Segregantes sem aristas, 120–148 cm, panícula 27,5–35 cm (sem estatística)','GBF-043','26; Fig. 3.1','07;19','S','G','discussao'],
['Proso millet (EUA)','Impacto de germoplasma de banco','Seleção direta de landraces do banco do USDA','9 de 15 cultivares de proso millet são seleções diretas; PI 436626 doou o caráter waxy','GBF-043','26','05;20','N','G','introducao'],
]
CAS=[['CAS-%04d'%(42+i)]+r for i,r in enumerate(K)]
N='Recomendada; NÃO está no acervo'
REF=[
['Muona, O.; Allard, R.W.; Webster, R.K.','1982','Evolution of resistance to Rhynchosporium secalis (Oud.) Davis in barley Composite Cross II','Theor. Appl. Genet. 61:209–214','03;18','Fonte primária da Tabela 3 de GBF-003',N+'; conferida na lista de GBF-003'],
['Saghai-Maroof, M.A.; Webster, R.K.; Allard, R.W.','1983','Evolution of resistance to scald, powdery mildew and net blotch in barley Composite Cross II populations','Theor. Appl. Genet. 66:279–283','03;18','Fonte primária da Tabela 4 de GBF-003',N+'; conferida na lista de GBF-003'],
['Doebley, J.F.; Goodman, M.M.; Stuber, C.W.','1985','(título a conferir — isozimas de raças mexicanas de milho)','(fonte a conferir)','03;05','Fonte da Tabela 5 de GBF-008',N+'; pendente de verificação'],
['Harlan, J.R.','1971','Agricultural origins: centers and noncenters','Science 174:468–474; doi:10.1126/science.174.4008.468','03;05','Clássico sobre centros de origem',N+'; conferida na lista de GBF-026'],
['Khoury, C.K.; Bjorkman, A.D.; Dempewolf, H. et al.','2014','Increasing homogeneity in global food supplies and the implications for food security','Proc. Natl. Acad. Sci. USA 111:4001–4006; doi:10.1073/pnas.1313490111','05;20','Homogeneização da dieta global',N+'; conferida na lista de GBF-026'],
['Stetter, M.G.; Thornton, K.; Ross-Ibarra, J.','2018','Genetic architecture and selective sweeps after polygenic adaptation to distant trait optima','PLoS Genet. 14:e1007794','03;04;15','Demografia e arquitetura genética (GBF-038)',N+'; conferida na lista de GBF-038'],
['Tanksley, S.D.; Nelson, J.C.','1996','Advanced backcross QTL analysis: a method for the simultaneous discovery and transfer of valuable QTLs from unadapted germplasm into elite breeding lines','Theor. Appl. Genet. 92:191–203','14;07;05','Base do AB-QTL (GBF-044; GBF-056)',N+'; volume e páginas de conhecimento geral — conferir'],
['Frisch, M.; Bohn, M.; Melchinger, A.E.','1999','Comparison of selection strategies for marker-assisted backcrossing of a gene','Crop Sci. 39:1295–1301','14;07','Estratégias de 2, 3 e 4 estágios (GBF-056)',N+'; volume e páginas a conferir'],
['Collard, B.C.Y.; Mackill, D.J.','2008','Marker-assisted selection: an approach for precision plant breeding in the twenty-first century','Phil. Trans. R. Soc. B 363:557–572','14','Revisão de referência sobre MAS',N+'; conferida na lista de GBF-035'],
['Meuwissen, T.H.E.; Hayes, B.J.; Goddard, M.E.','2001','Prediction of total genetic value using genome-wide dense marker maps','Genetics 157:1819–1829','15','Artigo seminal da seleção genômica',N],
['Cobb, J.N.; Juma, R.U.; Biswas, P.S. et al.','2019','Enhancing the rate of genetic gain in public-sector plant breeding programs: lessons from the breeder\'s equation','Theor. Appl. Genet. 132:627–645','10;09','Equação do melhorista aplicada a programas públicos',N+'; conferida na lista de GBF-047'],
['Hyten, D.L.; Song, Q.; Zhu, Y. et al.','2006','Impacts of genetic bottlenecks on soybean genome diversity','Proc. Natl. Acad. Sci. USA 103:16666–16671','03;05','Gargalos de diversidade em soja (GBF-036)',N+'; volume e páginas a conferir'],
['Cabral, C.B.; Milach, S.C.K.; Federizzi, L.C. et al.','2000','Genetics of naked grain oats in crosses with Brazilian genotypes','Genet. Mol. Biol. 23:851–854','02;19','Herança do grão nu em germoplasma brasileiro (GBF-021)',N+'; conferida na lista de GBF-021'],
]
n=[app('recursos_visuais.csv',VIS),app('metodos_equacoes.csv',MET),app('conceitos_evidencias.csv',CON),app('exemplos_casos.csv',CAS),app('referencias_recomendadas.csv',REF)]
p=B+'/conceitos_evidencias.csv'
rows=list(csv.reader(open(p,encoding='utf-8-sig'),delimiter=';'))
for r in rows:
    if r[0]=='CON-0025':
        r[5]+='; GBF-008'
        r[10]+=(' | L06: GBF-008 (Allard 1996) propõe pseudo-sobredominância por ligação funcional em repulsão (MET-0069) e heterose fixada em '
                'quadriplexos heteroalélicos de A. barbata; argumento contra a sobredominância no milho baseado em aloenzimas é fraco.')
with open(p,'w',encoding='utf-8-sig',newline='') as f: csv.writer(f,delimiter=';').writerows(rows)
print(n)
for fn in ['recursos_visuais.csv','metodos_equacoes.csv','conceitos_evidencias.csv','exemplos_casos.csv','referencias_recomendadas.csv']:
    print(fn, sum(1 for _ in csv.reader(open(B+'/'+fn,encoding='utf-8-sig'),delimiter=';'))-1)
