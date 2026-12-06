# GBFOR — Relatório do Lote L03: genética quantitativa, biometria e modelos mistos

Data: 06/12/2026. Lote executado sobre os PDFs do Drive já baixados. Todas as fichas seguem o modelo de 9 seções; as páginas citadas foram conferidas no texto extraído e, quando indicado, na imagem da página.

## 1. Documentos examinados (8; total acumulado: 23 de 69)

| ID | Obra | Págs. | Status | Observação |
|---|---|---|---|---|
| GBF-032 | Bernardo 2020, *Heredity* — "neogenética quantitativa" | 11 | Lido integralmente | CC BY 4.0; ensaio de opinião; sem figuras |
| GBF-041 | Cruz, Carneiro & Bhering 2021, *CBAB* — biometria | 11 | Lido integralmente | CC BY; 12 equações |
| GBF-011 | Ramalho & Lambert 2004, *RBMS* — biometria na era genômica | 22 | Lido integralmente | Licença não declarada; Tabs. 1–2 e Fig. 1 conferidas |
| GBF-053 | Resende & Alves 2022, *CBAB* — significância, acurácia e precisão | 19 | Lido integralmente | CC BY; 10 tabelas + apêndice |
| GBF-046 | Resende & Alves 2021, cap. 3 de *O eucalipto e a Embrapa* | 32 | Lido integralmente | **Livro e editores identificados** (Oliveira & Pinto Junior, Embrapa 2021, ISBN 978-65-87380-04-9, via repositório Alice) |
| GBF-025 | Castro et al. 2016, *Ciência Rural* — história do eucalipto | 9 | Lido integralmente | Complementar a GBF-046 (não é duplicata) |
| GBF-039 | Bernardo 2021, *Crop Science* — 90 anos de melhoramento preditivo | 10 | Lido integralmente | CC BY-NC-ND |
| GBF-001 | Allard & Hansche 1964, *Adv. Agron.* 16 | 45 | Lido integralmente | Escaneado com OCR; equações (1), (3) e (4) ilegíveis e indicadas como tal |

## 2. Principais conhecimentos recuperados

- **Duas escolas de genética quantitativa aplicada.** Bernardo (GBF-032) propõe aposentar VA, VD, VI e h² e usar variâncias dos candidatos, confiabilidade (i²) e modelos mistos. Cruz et al. (GBF-041) e Ramalho & Lambert (GBF-011) defendem a genética quantitativa clássica como base interpretativa da biometria. O GBFOR registra as duas como escolas, não como erro de uma delas.
- **Planejamento de experimentos por acurácia** (GBF-053):
  - fórmulas e tabelas de consulta para n (repetições) e l (ambientes) em função de h², $r_{ge}$ e da acurácia-alvo;
  - $F=\sigma^2_g/PEV$ em modelos mistos;
  - o CV, sozinho, não mede a qualidade experimental.
- **Melhoramento preditivo** (GBF-039): do método B de Jenkins (1934) ao GBLUP (1994) e ao RR-BLUP (2001). Os fios condutores são a alavancagem de dados e a informação de parentes. O parentesco entre as populações de treinamento e de teste é o fator mais limitante.
- **Seleção recorrente e modelos mistos em perenes** (GBF-046, 025): SRI, SRR com nove variantes, SRM e SRR-PSME; delineamento em V e 3 cruzamentos por genitor; cronologia BLP → IME → REML/BLUP → GWS → HG-BLUP; covariável de falhas; heterogeneidade de plantios clonais.
- **Genética de populações autógamas** (GBF-001):
  - taxa de cruzamento de 2–5%;
  - vantagem frequente dos heterozigotos, concentrada nos anos de estresse;
  - valores seletivos que oscilam de 0,30 a 1,36 entre anos;
  - famílias pequenas perdem alelos raros por deriva;
  - populações compostas igualam as cultivares locais em 10–15 gerações;
  - tamponamento individual × populacional.
- **Seleção assistida por marcadores** (GBF-011): a associação por ligação é transitória; a seleção assistida supera a fenotípica se p > h²; 88,2% de similaridade RFLP não implica equivalência agronômica.

### Testes solicitados

**Definições de herdabilidade** (GBF-050 × GBF-063, ampliado com GBF-032, 041 e 053; registrado como **CON-0042**):
- $H^2$ de média de entradas (Yan), i² (Bernardo), $h^2_m$ e $r^2_{\hat gg}$ (Resende & Alves) são **a mesma grandeza** na base de médias. Por exemplo, a fórmula de $i^2_{Clones}$ coincide termo a termo com a $H^2$ de média de entradas.
- A divergência é **terminológica**. A falha real, ilustrada por GBF-063, é **não declarar a unidade de seleção e o denominador**.
- **Recomendação GBFOR:** sempre explicitar a fórmula completa do denominador.

**Controvérsia da heterose** (CON-0025, atualizado):
- GBF-001 fornece a evidência primária do grupo de Allard: vantagem do heterozigoto em aptidão de **segmentos** marcados (compatível com sobredominância associativa), **epistasia** entre locos não ligados (paisagem P/p–R/r) e dependência ambiental (estresse).
- GBF-067 mede **variâncias de produção em milho**.
- As fontes medem coisas diferentes; as hipóteses não são mutuamente exclusivas. A literatura posterior, fora do acervo, deve ser verificada no L04 e no L05.

## 3. Achados críticos (leitura do GBFOR; não são afirmações dos autores)

| Doc. | Achado | Verificação |
|---|---|---|
| GBF-011 | A variância explicada pelo marcador em F2 é impressa como $(1-2c)\sigma^2_A$; o correto é $(1-2c)^2\sigma^2_A$, portanto p é quadrática em c, não "linear" | Coerência com o termo não explicado $4c(1-c)$ |
| GBF-011 | Tabela 2 com rótulos de genótipo trocados e legenda com bb = 4 contra 2 na tabela; Cov = 3,20 confirmada | Recalculada |
| GBF-011 | Proteína "1,09 → 2,89 mg/g" implausível; datas e nomes históricos imprecisos (Morgan 1922; "Stanley, Cohen e Brown"; "Simian papiloma") | Conferir na fonte primária |
| GBF-053 | A ponte acurácia ↔ p-valor vale só para 1 gl. Com 20 genótipos, F = 5,26 (r = 0,90) dá p ≈ 5 × 10⁻¹³, não 2% | Cálculo de χ²/gl |
| GBF-053 | Tabela 2: F de 5,43 e 36,0 deveriam ser 5,26 e 50,25. Tabela 10: coluna n = 4 errada para r = 0,70; cabeçalho com F = 5,02; texto da seção de ensaios copiado da seção anterior | Recalculado |
| GBF-053 | Eq. 13 (n em ensaios multiambientes) correta; artefato de parametrização: com h² fixo, n cai quando $r_{ge}$ cai | Derivação independente |
| GBF-039 | "5460 híbridos duplos de 15 linhagens" deveria ser **4095** (1365 × 3) | Combinatória; coerente com Rinke (1485 = 495 × 3) |
| GBF-041 | Eq. 11 ($H^2=\beta_{PF}$) é ambígua: um genitor estima ½h² | Fisher 1918, via GBF-032 |
| GBF-046 | No exemplo de $het_p$, as proporções somam 1,0555 | Recalculado |
| GBF-025 | O texto afirma estagnação das publicações em português, mas a Fig. 1B mostra crescimento; "Mori 1886" e "*E. pirulalis*" são erros de digitação | Imagem da Fig. 1 |
| GBF-001 | "Allard & Jain 1962, *Evolution* 14" provavelmente é o vol. 16; legenda "1982" | Conferir |

## 4. Recursos visuais identificados (19 registros: VIS-0049 a VIS-0067)

- **Reproduzíveis com atribuição (CC BY):**
  - GBF-053: Tabela 8 (n × h² × acurácia), Tabelas 9–10, Figura 1, Tabelas 2–3 (com ressalva).
- **Reproduzíveis sem modificação (CC BY-NC-ND):**
  - GBF-039: Figura 1 (tabela de Rinke 1944).
- **Somente como referência para versões autorais:**
  - GBF-001 (© Elsevier): Fig. 3 (paisagem adaptativa), Fig. 9 (produção de populações compostas), Figs. 10–14 (deriva), Tabelas I–III;
  - GBF-011: Tabelas 1–2 e fluxograma da soja RR;
  - GBF-046: delineamento em V, Venn de inferência, cronologia;
  - GBF-025: Fig. 1 (incremento médio anual) e Tabela 1 (h²).
- **Melhores candidatos para aula:** Tabela 8 de GBF-053 (consulta direta); eqs. 1–3 de GBF-039 ("o GBLUP é um método B de Jenkins generalizado"); Tabela 2 de GBF-011 (exercício com correção); Fig. 3 de GBF-001 (paisagem de Wright com dados reais).

## 5. Produtos gerados ou atualizados

| Arquivo | Conteúdo |
|---|---|
| `01_fichas/` | +8 fichas (total: 23) |
| `02_bancos/recursos_visuais.csv` | +19 (total: 67) |
| `02_bancos/metodos_equacoes.csv` | +13 (total: 37): confiabilidade, acurácia via F, n e l para acurácia-alvo, ganho em três formas, heterose $d\Delta^2$, eficiência da seleção assistida, retrocruzamento, método B de Jenkins × GBLUP, resposta em meios-irmãos e irmãos completos, $het_p$, t e F de equilíbrio |
| `02_bancos/conceitos_evidencias.csv` | +14 (total: 54); 2 novas controvérsias (CON-0042 herdabilidade; CON-0046 p-valor × acurácia); CON-0025 atualizado |
| `02_bancos/exemplos_casos.csv` | +7 (total: 21), incluindo **CAS-0020, misturas de híbridos de sorgo forrageiro** (Kramer & Loden 1963, via GBF-001) |
| `02_bancos/referencias_recomendadas.csv` | +10 (total: 34): Hallauer et al. 2010; Falconer & Mackay 1996; Piepho & Möhring 2007; Cullis et al. 2006; Resende & Duarte 2007; Finlay & Wilkinson 1963; Allard & Workman 1963; Jenkins 1934; Meuwissen et al. 2001; Troyer & Rocheford 2002 |
| `00_inventario/registro_leitura.csv`, matriz (CSV/XLSX) e distribuição temática | +8 registros; matriz atualizada pelo script |

**Correções de metadados:**
- GBF-046 ganhou livro, editores, editora e ISBN;
- foram confirmadas as licenças de GBF-032 (CC BY 4.0), GBF-039 (CC BY-NC-ND), GBF-041 e GBF-053 (CC BY).

**Lacuna para forrageiras:** os 8 documentos são gerais ou de milho e eucalipto. Os pontos forrageiros diretos são:
- misturas de sorgo forrageiro (GBF-001);
- seleção recorrente em alfafa e azevém e repetibilidade em *Panicum maximum* (Braz et al. 2015, citado em GBF-032).

## 6. Pendências

- **Conferir na fonte primária:**
  - Dudley (1977) e Dudley & Lambert (1992), unidade da proteína;
  - Troyer & Rocheford (2002);
  - Resende & Barbosa (2005), eficiências de 37%, 7% e 6%;
  - Raymond (1995) e Cornelius (1994), h² = 0,89;
  - Allard & Jain (1962), volume.
- **Licenças a confirmar:** GBF-011 (*RBMS*) e GBF-025 (*Ciência Rural*).
- **GBF-046:** página final do capítulo.
- **Pendências anteriores que continuam:** Lande & Thompson (1990), Weir & Cockerham (1973), Souza Júnior (1989), Bauman (1981); paginação final de GBF-055; licença de GBF-015; livros acima de 10 MB (L08).

## 7. Próxima unidade de trabalho

**L04, Genômica, predição e futuro do melhoramento** (7 documentos):
- GBF-030;
- GBF-049;
- GBF-040;
- GBF-066;
- GBF-058;
- GBF-031;
- GBF-048.

Foco adicional: verificar a literatura recente sobre as bases da heterose (CON-0025) e o desempenho do GBLUP × aprendizado de máquina (CON-0048).
