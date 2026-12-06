# GBFOR — Relatório do Lote L04: genômica, predição e futuro do melhoramento

Data: 06/12/2026. Leitura integral de 7 documentos (102 páginas), com conferência de figuras e tabelas na imagem das páginas. Este lote também fez uma checagem de literatura recente para os conceitos CON-0025 (heterose) e CON-0048 (predição genômica).

## 1. Documentos examinados (7; total acumulado: 30 de 69)

| ID | Referência | Tipo | Licença | Ficha |
|---|---|---|---|---|
| GBF-040 | Crossa et al. 2021, *Front. Plant Sci.* 12:651480 | Opinião | CC BY | `01_fichas/GBF-040.md` |
| GBF-030 | Wallace, Rodgers-Melnick & Buckler 2018, *Annu. Rev. Genet.* 52:421–444 | Revisão | © Annual Reviews | `01_fichas/GBF-030.md` |
| GBF-049 | Varshney et al. 2021, *Trends Plant Sci.* 26:631–649 | Revisão | CC BY 4.0 | `01_fichas/GBF-049.md` |
| GBF-066 | Fritsche-Neto et al. 2025, *Crop Sci.* 65:e70175 | Revisão convidada | CC BY-NC-ND | `01_fichas/GBF-066.md` |
| GBF-058 | Bassi, Sanchez-Garcia & Ortiz 2023, *Plant Genome* e20368 | Perspectiva | CC BY-NC-ND | `01_fichas/GBF-058.md` |
| GBF-031 | Bailey-Serres et al. 2019, *Nature* 575:109–118 | Revisão | © Springer Nature | `01_fichas/GBF-031.md` |
| GBF-048 | Swarup et al. 2021, *Crop Sci.* 61:839–852 | Revisão (indústria) | CC BY | `01_fichas/GBF-048.md` |

O lote é formado por revisões e perspectivas. Nenhum dos sete documentos traz dados experimentais próprios, exceto a PCA de GBF-048, que usa dados da empresa dos autores. Todos os números citados nas fichas são de terceiros e estão marcados como tais.

## 2. Principais conhecimentos recuperados

- **Periodização e narrativa:** o esquema Breeding 1.0–4.0 (GBF-030) e o balanço "previsões de 1998 × 2023" (GBF-058) dão a abertura de uma disciplina. A equação do ganho genético, com um fator por seção, serve de roteiro de aula (GBF-058).
- **Genética de populações aplicada ao melhoramento** (GBF-030):
  - interferência de Hill-Robertson;
  - carga deletéria e custo da domesticação;
  - pseudo-sobredominância;
  - dominância de subgenoma em poliploides;
  - modelo de Fisher-Orr e os retornos decrescentes dos QTL.
- **Melhoramento genômico** (GBF-049): o GAB 2.0 reúne melhoramento por haplótipos, desenho genômico, PAGE/RAGE, OCS em bancos de germoplasma evolutivos, predição de híbridos e *speed breeding*. O Box 1 é um catálogo de produtos de MAS.
- **Melhoramento preditivo** (GBF-066, 040):
  - **Tabela 1** com os esquemas de validação cruzada CV0, CV1, CV2, CV00 e *forward*;
  - funil do *pipeline* com h² crescente;
  - análise em dois estágios (genótipo fixo ou desregressão);
  - envirômica com SIG e zonas de melhoramento;
  - HTP × fenômica;
  - MTGS (vantagem limitada a arquiteturas com QTL maiores e a dados faltantes);
  - simulação estocástica.
- **Fisiologia e genes maiores para estresses** (GBF-031):
  - SUB1A (quiescência) × SNORKEL (escape);
  - HKT1 (+25% em solo salino);
  - DRO1 e *hydropatterning*;
  - T6P;
  - engenharia da fotossíntese (+14–20% e +40% de biomassa em tabaco);
  - fixação de N em cereais;
  - apomixia sintética.
- **Diversidade genética na prática comercial** (GBF-048): diversidade × variação; arraste de ligação × fundo genético; pools por classe de mercado; Tabela 1 com 10 a 25 anos até a cultivar; onde inserir a edição.

### Testes solicitados no L03

**CON-0025, bases da heterose (atualizado):**
- GBF-030 reúne evidências de **pseudo-sobredominância**. QTL "sobredominantes" foram separados em alelos dominantes em repulsão em milho (Graham et al. 1997) e sorgo (Li et al. 2015), e a sobredominância aparente desaparece após acasalamento ao acaso.
- **Literatura recente** (PubMed; apenas resumos conferidos, documentos fora do acervo):
  - Huang et al. 2016, *Nature* 537:629–633: 10 074 F2 de 17 cruzamentos de arroz híbrido; nenhum loco comum a todos os grupos; dominância parcial por loco;
  - revisões de Dan et al. 2025 (*Adv. Genet.*) e Huang et al. 2026 (*J. Genet. Genomics*): **não há mecanismo universal**; as contribuições variam por caráter, tecido, ambiente e espécie.
- **Síntese do GBFOR:** para heterose de produção em milho e arroz, a explicação mais apoiada é a **dominância, inclusive a dominância parcial de alelos deletérios, somada à ligação em repulsão**. A sobredominância verdadeira não está excluída para locos específicos, e a epistasia é relevante em algumas espécies, como o trigo.

**CON-0048, GBLUP × aprendizado de máquina (atualizado):**
- GBF-066 cita estudos em que SEL e RF superaram o GBLUP (pinus, café), mas reconhece incerteza com pouca repetição e redes esparsas.
- **Literatura recente** (PubMed; resumos):
  - Kusmec et al. 2026, *G3*: redes profundas não superam GBLUP ou RKHS;
  - Verbrigghe et al. 2025: RF e XGBoost equivalem ao GBLUP bayesiano em soja;
  - **Adewale et al. 2026**, aveia para biomassa: GBLUP, BayesB e RF semelhantes; o ganho real (mais de 2×) veio de **modelos multivariados com caracteres secundários**;
  - **Aono et al. 2022**, *Urochloa decumbens* e *Megathyrsus maximus*: ML com ganho de mais de 50% em populações biparentais. É preciso conferir o esquema de validação.
- **Síntese do GBFOR:** **não há superioridade geral do ML**. O parentesco entre treinamento e teste, o esquema de validação e o uso de caracteres secundários pesam mais que a classe de modelo.

## 3. Achados críticos (leitura do GBFOR; não são afirmações dos autores)

| Doc. | Achado | Pág. |
|---|---|---|
| GBF-066 | O texto diz que 0,23 → 0,37 é "quase 50%"; o aumento relativo é **≈ 61%** | 12 |
| GBF-066 | A seleção genômica é atribuída a Crossa (1990), que trata de ensaios multilocais e é anterior à seleção genômica; o correto é Meuwissen et al. 2001 | 11 |
| GBF-066 | O "estudo nacional com dados reais" (Bahia et al. 2025) é um *preprint* | 4 |
| GBF-048 | A relação aditiva média ≈ 0 é lida como diversidade, mas é ≈ 0 **por construção** na matriz centrada (Endelman 2011) | 844 |
| GBF-048 | A Fig. 2 confunde variância fenotípica e genética; a erosão a cerca de 3% em 5 ciclos é incompatível com o modelo infinitesimal que o texto invoca | 843 |
| GBF-058 | A Fig. 1 tem eixo "genetic gain", mas a legenda inclui manejo; não é ganho genético | 3 |
| GBF-058 | A equação do ganho usa "variância" no numerador; o correto é σ_A | 4 |
| GBF-049 | "Mais de 130 cultivares por GAB" vem de um relatório do Greenpeace; também cita um dado não publicado (guandu) | 631; 641 |
| GBF-049 | Frase confusa sobre PAGE ("todos os QTN") | 643 |
| GBF-030 | A equação da Fig. 5 não define os termos; a ref. 15 tem ano inconsistente (2015 × GigaScience 7) | 433 |
| GBF-031 | "Macronutrients", provavelmente por "micronutrients" | 109 |
| GBF-040 | Erros de referência (Grattapaglia 2018; Ibba) | — |

**Divergência entre fontes (CON-0066):** sobre o papel da edição gênica, GBF-030 diz que ela "quase certamente substituirá os cruzamentos"; GBF-058 julga improvável até 2050 combinar vários alelos por edição e mantém a MAS; GBF-048 recomenda editar no início do *pipeline*. São projeções, não evidências, e GBF-048 tem conflito de interesse declarado.

## 4. Recursos visuais identificados (28 registros: VIS-0068 a VIS-0095)

**Prioridade para aula e palestra:**
- funil do *pipeline* (GBF-066, Fig. 1; CC BY-NC-ND, reproduzir sem alterar);
- Tabela 1 de validação cruzada (GBF-066);
- esquema GAB 2.0 (GBF-049, Fig. 2; CC BY);
- Box 1 de produtos de MAS (GBF-049);
- *B. oleracea* (GBF-048, Fig. 1; CC BY) e Tabela 1 de estágios e tempos (GBF-048).

**Apenas como referência para esquemas autorais** (licença fechada): Breeding 1.0–4.0 (GBF-030, Fig. 1); seleção tradicional × genômica (GBF-030, Fig. 5); vias para produtividade sob estresse (GBF-031, Fig. 2).

**Exercício crítico:** GBF-058, Fig. 1, e GBF-048, Fig. 2.

## 5. Produtos gerados ou atualizados

| Arquivo | Alteração |
|---|---|
| `01_fichas/` | +7 fichas: GBF-040, 030, 049, 066, 058, 031, 048 |
| `02_bancos/recursos_visuais.csv` | +28 (total: 95) |
| `02_bancos/metodos_equacoes.csv` | +6 (total: 43): MET-0038 a 0043 (regressão com indicador de inclusão, modelo envirômico, dois estágios, CV0–CV00, seleção condicional, equação de Bassi) |
| `02_bancos/conceitos_evidencias.csv` | +19 (total: 73): CON-0055 a 0073; **CON-0025 e CON-0048 atualizados** |
| `02_bancos/exemplos_casos.csv` | +9 (total: 30): CAS-0022 a 0030 (SUB1, HKT1, sorgo em banco de germoplasma, trigo híbrido, HTP + GS, cereja, arraste de ligação, PSY1, *B. oleracea*) |
| `02_bancos/referencias_recomendadas.csv` | +13 (total: 47), incluindo **Aono et al. 2022 e Martins et al. 2023 (*Urochloa*/*Megathyrsus*)**, prioridade para forrageiras |
| `00_inventario/registro_leitura.csv` | +7 linhas (30 documentos lidos) |
| `00_inventario/matriz_bibliografica.csv/.xlsx` | Regenerada com `tools/atualizar_matriz.py` |

## 6. Pendências

- **Fontes primárias a conferir:**
  - Heffner et al. 2010 (h² ≥ 0,2);
  - Jenko et al. 2015 (PAGE);
  - Zhao et al. 2015 (0,89);
  - Yu et al. 2016 (299/962);
  - Crain et al. 2018 (0,23/0,37);
  - Munns et al. 2012;
  - Aono et al. 2022 (esquema de validação do ganho de mais de 50%).
- **GBF-031:** confirmar o número do fascículo (7781), que não está impresso no PDF.
- **GBF-048:** o suplemento (Fig. S1) não está no acervo.
- **Pendências anteriores que continuam:**
  - Dudley 1977; Troyer & Rocheford 2002; Resende & Barbosa 2005; Raymond/Cornelius h² = 0,89; Allard & Jain 1962; Lande & Thompson 1990; Weir & Cockerham 1973; Souza Júnior 1989; Bauman 1981;
  - licenças de GBF-011, 025 e 015;
  - paginação de GBF-055;
  - página final de GBF-046;
  - livros acima de 10 MB (L08).
- **Lacuna do acervo:** não há documento sobre predição genômica em forrageiras tropicais. Sugiro incluir Aono et al. 2022 e Martins et al. 2023 na pasta do Drive.

## 7. Próxima unidade de trabalho

**L05, Experimentação, G×A, métodos e estudos de caso** (9 documentos, cerca de 132 p.): GBF-065, 051, 034, 029, 016, 042, 068, 054 e 013. O plano vem do `RELATORIO_ETAPA01.md`.

Foco adicional: ligar G×A e envirômica (GBF-066) aos documentos de experimentação, e checar se GBF-054 (*speed breeding*) trata de plantas de dia curto ou perenes.
