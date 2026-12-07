# GBFOR — Relatório do Lote L05: experimentação, G×A, métodos e estudos de caso

Data: 07/12/2026. Fichas em `01_fichas/`; bancos em `02_bancos/`; registro e matriz em `00_inventario/`.

## 1. Documentos examinados (9; total acumulado: 39 de 69)

| ID | Referência resumida | Tipo | Leitura |
|---|---|---|---|
| GBF-065 | dos Santos et al. 2024, *Sugar Tech* (grid-plot × p-rep) | Simulação metodológica | Integral (sem suplemento) |
| GBF-051 | Bernardo 2022, *Crop Sci.* 62:1107–1114 (outliers) | Simulação | Integral |
| GBF-034 | Cooper et al. 2020, *Crop Sci.* (ganho genético e lacuna de produtividade) | Original metodológico | Integral (Figs. 5–6 como imagem; sem suplemento) |
| GBF-029 | van Ginkel & Ortiz 2018, *Crop Sci.* 58:17–30 (HELP) | Revisão e interpretação | Integral (Fig. 1 e equações como imagem) |
| GBF-016 | Federizzi et al. 2012, *CBAB* 12(S2):67–74 (pós-melhoramento) | Revisão e opinião | Integral (Fig. 1 como imagem) |
| GBF-042 | Maranna et al. 2021, *Sci. Rep.* 11:22853 (soja NRC 128) | Estudo de caso | Integral (sem suplemento) |
| GBF-068 | Oberson et al. 2026, *Exp. Agric.* 62:e16 (ensaios de agricultores, Zâmbia) | Original experimental | Integral (sem suplemento) |
| GBF-054 | Sharma et al. 2022, *J. Plant Growth Regul.* (speed breeding) | Revisão narrativa | Integral |
| GBF-013 | Trethowan et al. 2007, *Plant Breed. Rev.* 28:39–58 (Revolução Verde no trigo) | Capítulo de revisão | Integral (Fig. 2.2 como imagem) |

## 2. Principais conhecimentos recuperados

- **Experimentação de fases iniciais (GBF-065):** delineamento baseado em modelo (critério A, AR1⊗AR1). Os *p-rep* sem testemunhas foram ligeiramente melhores que o *grid-plot*, e a análise conjunta foi sempre melhor que a individual. MET-0044 a 0046.
- **Escolha de cruzamentos (GBF-051 + GBF-029):** a **média dos pais** prediz a cauda superior, e σ_L acrescenta pouco (Bernardo). Isso dialoga com Jinks & Pooni e com o HELP, que testa o F₁ em MET para escolher de quais cruzamentos derivar linhagens.
- **Ganho genético reinterpretado (GBF-034 + GBF-013):**
  - Cooper et al. tratam o ganho como **deslocamento de fronteira biofísica**: o Yp da fronteira Q80% subiu de 9,08 para 18,40 Mg/ha entre os grupos ERA, enquanto a TE quase não mudou;
  - Trethowan et al. mostram que o ganho medido **depende do ambiente de avaliação**: 2,07% ao ano sem fungicida contra 0,52% com fungicida.
- **G×A ligada a envirômica e experimentação (foco pedido no L04):**
  - **GBF-034:** caracterização de 2282 grades por modelo de crescimento; a interação G×M é estruturada no espaço (cresce para oeste). A recomendação vira uma decisão local entre genótipo, manejo ou combinação. É a "envirômica biofísica", complementar à envirômica estatística de GBF-066.
  - **GBF-068:** a interação G×F em fazendas **não se repete entre anos** (σ²_GF = 0; σ²_GFY = 0,17), e σ²_G ≫ σ²_GE. Para a seleção, essa parte da G×A é ruído. A decomposição por covariáveis de manejo (Eq. 5) é o equivalente participativo da regressão fatorial.
  - **GBF-016 e GBF-042:** mostram a ponta final, a recomendação: a regra de "≥ 5% sobre a melhor testemunha", redes de VCU e GGE com poucos ambientes.
  - Síntese registrada em CON-0035 (atualizado), CON-0079, CON-0080 e CON-0088.
- **Speed breeding (GBF-054), resposta à pergunta do L04:**
  - **dias curtos:** cobertos (Jähne et al. 2020: 10 h de luz, LED azul; arroz com 14 h e depois 10 h);
  - **perenes e forrageiras:** **não cobertos**;
  - **busca no PubMed (07/12/2026):** nenhum protocolo para forrageiras; só revisões de frutíferas perenes (Mir et al. 2026, [doi:10.1007/s12298-026-01713-7](https://doi.org/10.1007/s12298-026-01713-7)) e protocolos de dia curto mais sólidos (Bhatta et al. 2021, [doi:10.1016/j.pbi.2020.101986](https://doi.org/10.1016/j.pbi.2020.101986); Kabade et al. 2024, *SpeedFlower*, [doi:10.1111/pbi.14245](https://doi.org/10.1111/pbi.14245)). Para gramíneas tropicais, a via de encurtar ciclos citada na literatura recuperada é a seleção genômica (Simeão et al. 2021, [doi:10.3389/fpls.2021.665195](https://doi.org/10.3389/fpls.2021.665195)).
- **Pós-melhoramento no Brasil (GBF-016):** registro (VCU/RNC) × proteção (DHE/SNPC); fluxo de semente genética da aveia da UFRGS.

## 3. Achados críticos (leitura do GBFOR; não são afirmações dos autores)

- **GBF-042:** a superioridade da NRC 128 foi calculada com a **nova cultivar no denominador**. Os valores reais são ~10,8% (não 9,76%) e ~25,8% (não 20,51%). Há também "kg/parcela" no lugar de g, G57 duplicado na lista do MGIDI e um teste de alagamento com só 3 genótipos.
- **GBF-029:** a equação do melhorista está impressa com **soma de desvios-padrão** no denominador (conferido como imagem); o texto confunde dominância com ação aditiva; *Apios americana* aparece como amendoim.
- **GBF-013:**
  - citações **Ortiz-Monasterio 1997a e 1997b trocadas** (eficiência de N × qualidade);
  - intercepto da Fig. 2.2 impresso como 10³, quando deveria ser 10⁵ (conferido pela reta);
  - "Everson" é Evenson.
- **GBF-068:**
  - erros-padrão maiores que as estimativas em 2023, e "1ª capina" e "chuva" com resultados idênticos (fatores confundidos);
  - α = 0,10 declarado, mas p = 0,08 chamado de "não significativo";
  - interesses concorrentes declarados como "*none*", apesar do vínculo com a KWS.
- **GBF-034:** os erros-padrão de bootstrap não medem a incerteza do modelo; as fronteiras foram ajustadas sobre BLUPs encolhidos; ET₀ empírico 145 mm maior indica secas da população-alvo não amostradas.
- **GBF-054:** fisiologia da luz incorreta ("luz azul regula Pfr"); "> 99% de genoma recorrente com 1–2 retrocruzamentos" sem fonte; contradições sobre custo.
- **GBF-016:** legislação de 2012 já alterada; referência Tavares et al. (2011) com volume de 2001.
- **GBF-065 e GBF-051:** registrados nas fichas (arredondamentos; h² em vez de h).

## 4. Recursos visuais identificados (37 registros: VIS-0096 a VIS-0132)

**Destaques para aula:**
- GBF-034, Figs. 2 e 5 (mapa de calor GY–ET; ganho como deslocamento da fronteira);
- GBF-029, Fig. 1 (ciclo HELP);
- GBF-016, Fig. 1 (fluxo de semente da aveia);
- GBF-013, Tabela 2.1 (marcos da Revolução Verde, com 'Frontana' e 'IAS20' brasileiros) e Fig. 2.1 (semianões × N);
- GBF-068, Tabela 4 (componentes de variância em fazendas).

**Para exercícios de detecção de erro:** GBF-042, Tabela 8; GBF-013, Fig. 2.2; GBF-029, equação da p. 27.

**Licenças:**
- CC BY (reproduzíveis e adaptáveis): GBF-042 e GBF-068;
- CC BY-NC-ND (reprodução sem modificação): GBF-034, GBF-029 e GBF-051;
- só referência: GBF-065, GBF-054 e GBF-013;
- a confirmar: GBF-016.

## 5. Produtos gerados ou atualizados

- **Fichas:** `01_fichas/GBF-065, 051, 034, 029, 016, 042, 068, 054, 013.md`.
- **Bancos:**

| Banco | Novos registros | Total |
|---|---|---|
| `recursos_visuais.csv` | 37 (VIS-0096–0132) | 132 |
| `metodos_equacoes.csv` | 16 (MET-0044–0059) | 59 |
| `conceitos_evidencias.csv` | 22 (CON-0074–0095); CON-0025 e CON-0035 atualizados | 95 |
| `exemplos_casos.csv` | 11 (CAS-0031–0041) | 41 |
| `referencias_recomendadas.csv` | 13 | 60 |

- **Registro de leitura:** 9 linhas (L05), total de 39 documentos lidos. A matriz bibliográfica foi atualizada.

## 6. Pendências

- **Fontes primárias a conferir:**
  - Moehring et al. 2014 (título e frase citada em GBF-065);
  - como Bernardo 2021 obtém 2,13 σ_L (GBF-051);
  - Sayre et al. 1998 (intercepto e r² da Fig. 2.2);
  - Bell et al. 1995 (páginas);
  - Tavares et al. 2011 (volume);
  - Olivoto & Nardino 2021 (MGIDI, versão publicada).
- **Licença** de GBF-016 (CBAB 2012).
- **Legislação brasileira de sementes e cultivares vigente** (Decreto 10.586/2020), para atualizar CON-0085.
- **Suplementos ausentes:** GBF-065, GBF-034, GBF-042 e GBF-068.
- **Pendências anteriores** (L03/L04) continuam como listadas em `RELATORIO_LOTE_L04.md`.
- **Lacunas do acervo para forrageiras:**
  - speed breeding em forrageiras (nada localizado);
  - ensaios em fazendas com forrageiras;
  - estudos ERA de cultivares forrageiras.

## 7. Próxima unidade de trabalho

**L06, Recursos genéticos, evolução e genética molecular** (12 documentos, cerca de 164 p.): GBF-008, 003, 026, 038, 043, 044, 035, 056, 047, 036, 021 e 018. O plano vem do `RELATORIO_ETAPA01.md`.

Foco adicional: ligar os documentos de domesticação e diversidade ao debate sobre erosão genética de GBF-013 (Reif et al. 2005) e à base genética de forrageiras apomíticas.
