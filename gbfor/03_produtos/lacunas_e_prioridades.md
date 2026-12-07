# Lacunas da base GBFOR e prioridades de complementação

Consolidação das Etapas 03–04 (2026-12-07). Os números vêm de [`cobertura_tematica.csv`](cobertura_tematica.csv), que `tools/gerar_visoes.py` regenera. A análise abaixo é interpretação minha sobre esses números e sobre as fichas lidas. Ela não substitui uma busca bibliográfica sistemática.

## 1. Estado da base

- Acervo: 69 documentos na matriz, **todos lidos integralmente** (L01–L09 e L08-txt). Os cinco livros grandes (GBF-002, 004, 006, 007 e 022) foram concluídos em 07/12/2026 a partir dos textos .txt completos enviados pelo usuário (ver `RELATORIO_LOTE_L08_TXT.md`). Em GBF-022 os caps. 3–21 foram lidos por resumo, conclusão e busca dirigida, e no Harlan 1992 a lista de referências não veio no .txt.
- Bancos: 201 conceitos e evidências (CON), 90 métodos e equações (MET), 241 recursos visuais (VIS), 84 casos (CAS) e 90 referências complementares, já sem duplicatas.
- Recorte forrageiras: 15 obras, 53 CON, 7 MET, 30 VIS e 25 CAS (ver [`recorte_forrageiras.md`](recorte_forrageiras.md)).

## 2. Lacunas por tema, em ordem de prioridade para o GBFOR

| Prioridade | Tema | Evidência da lacuna (cobertura atual) | Consequência prática |
|---|---|---|---|
| 1 | **06 Sistemas reprodutivos, poliploidia e apomixia** | 17 obras tocam o tema, nenhuma como principal. Os livros do L08-txt trouxeram 5 casos forrageiros (capim-buffel, *Poa*, *Lolium* alotetraploide, *Sorghum halepense*, *B. deflexa*) e a Tabela 20.1 de Poehlman, mas o modelo genético da apomixia que eles ensinam (dois genes, 1966) está superado. Continua sem fonte primária sobre ASGR/BBML e herança polissômica. | Uma aula sobre *Urochloa* e *Megathyrsus* já tem a parte clássica (capim-buffel, Hanna et al. 1973), mas a genética moderna ainda depende de referências não lidas (seção 3.2). |
| 2 | **15 GWAS e seleção genômica, aplicada a forrageiras** | São 28 obras e 19 CON, mas nenhum caso forrageiro. A discussão em forrageiras se apoia em CON-0007 (posição de Bouton 2023, GBF-059) e GBF-028. | Falta evidência experimental de acurácia em poliploides apomíticos e em leguminosas autotetraploides. |
| 3 | **19b Leguminosas forrageiras** | Alfafa e trevo-de-cheiro ganharam casos e método com Stoskopf e Poehlman (sintética, policruzamento, seleção recorrente: CAS-0078, CAS-0080, CAS-0082; MET-0088). Leguminosas tropicais seguem com um caso só (CAS-0004, *Stylosanthes*). | *Arachis pintoi*, *Stylosanthes* e *Leucaena* continuam sub-representados; a base de leguminosas é temperada e de 1993–1995. |
| 4 | **13 Modelos mistos para perenes com cortes repetidos** | São 16 obras e 16 MET, mas só 1 caso forrageiro (GBF-063, plantas individuais). Não há modelo de medidas repetidas, repetibilidade ou permanência entre cortes. | Esse é o delineamento típico da avaliação de forrageiras perenes, e a base não oferece o modelo pronto. |
| 5 | **16 Fenotipagem, fenômica e IA** | São 3 CON, 2 MET e 2 casos, nenhum em forrageiras. | Falta base para estimativa de biomassa por sensores, que é o gargalo do melhoramento de forrageiras. |
| 6 | **19d Avaliação animal e pastejo** | Há um caso (CAS-0001) e um conceito central (CON-0002, mérito indireto da cultivar). | A ligação entre ganho genético na planta e produto animal está pouco documentada. |
| 7 | **11 Índices multicaracteres** | São 13 CON e 5 MET, nenhum caso forrageiro. | Valor nutritivo, produção e persistência são selecionados juntos em forrageiras, e a base não tem exemplo aplicado. |
| 8 | **17 Biotecnologia e edição** | Há 1 método e 3 casos. | A apomixia sintética (MiMe e BBM1) aparece só via GBF-031 e Khanday et al. 2019 (ainda não lido). |
| 9 | **21 Perenes, florestais e nativas** (proposto) | São 2 obras. | Gramíneas nativas brasileiras (*Paspalum*, *Axonopus*) não estão representadas. |

Temas bem cobertos para uso imediato: 07, 09, 10, 12, 20 e 05. Cada um tem pelo menos 25 recursos visuais e pelo menos 7 casos.

## 3. Referências para fechar as lacunas

### 3.1 Já registradas antes da consolidação (citadas em documentos lidos)

Miles 2007 (apomixia em forrageiras tropicais), Casler & Brummer 2008 (ganhos esperados em perenes), Boller et al. 2010 (forrageiras temperadas), Simeão et al. 2021 (seleção genômica em forrageiras tropicais), Aono et al. 2022, Martins et al. 2023 e Khanday et al. 2019. Todas estão em [`referencias_por_tema.md`](referencias_por_tema.md).

### 3.2 Acrescentadas nesta consolidação

Os metadados e o DOI destas referências foram conferidos no PubMed em 2026-12-07. Elas não foram lidas e ainda não estão no acervo.

| Lacuna | Referência | DOI |
|---|---|---|
| 06 | Conner et al. 2015, *PNAS* 112:11205–11210. Mostra que PsASGR-BBML induz partenogênese em milheto sexual. | [10.1073/pnas.1505856112](https://doi.org/10.1073/pnas.1505856112) |
| 06/14 | Worthington et al. 2016, *Genetics* 203:1117–1132. Mapeia a ASGR em *B. decumbens* e testa o marcador diagnóstico do modo reprodutivo. | [10.1534/genetics.116.190314](https://doi.org/10.1534/genetics.116.190314) |
| 06/14 | Worthington et al. 2019, *BMC Genomics* 20:41. Mostra a ASGR-BBML em *U. humidicola* hexaploide. | [10.1186/s12864-018-5392-4](https://doi.org/10.1186/s12864-018-5392-4) |
| 19a | Ferreira et al. 2021, *Front. Plant Sci.* 12:770461. Revisão de genética e genômica de *Urochloa*. | [10.3389/fpls.2021.770461](https://doi.org/10.3389/fpls.2021.770461) |
| 05/06 | Tomaszewska et al. 2023, *Ann. Bot.* 131:87–108. Ploidia e composição genômica de 362 acessos de *Urochloa*. | [10.1093/aob/mcab147](https://doi.org/10.1093/aob/mcab147) |
| 14 | Moraes et al. 2023, *Theor. Appl. Genet.* 136:238. Mapa com dosagem alélica em *U. humidicola*. | [10.1007/s00122-023-04485-w](https://doi.org/10.1007/s00122-023-04485-w) |
| 15 | Simeão et al. 2026, *Mol. Breed.* 46:120. Matriz G com dosagem e GWAS para cigarrinha e modo reprodutivo em *Urochloa*. | [10.1007/s11032-026-01740-y](https://doi.org/10.1007/s11032-026-01740-y) |
| 19b/15 | Nazzicari et al. 2024, *Genes* 15:449. Parametrização da dosagem na seleção genômica de alfafa. | [10.3390/genes15040449](https://doi.org/10.3390/genes15040449) |
| 19b/18 | Medina et al. 2020, *Int. J. Mol. Sci.* 21:3361. GWAS e GS para tolerância salina em alfafa. | [10.3390/ijms21093361](https://doi.org/10.3390/ijms21093361) |

Fonte dos metadados: PubMed.

### 3.3 Lacunas ainda sem referência verificada

Para as lacunas 4 (medidas repetidas e permanência em perenes), 5 (fenotipagem de biomassa forrageira por sensores), 6 (avaliação animal), 7 (índices em forrageiras) e 9 (nativas), ainda não conferi nenhuma referência. Só busquei a lacuna 5, no PubMed, e a busca não retornou resultados. Essas áreas são publicadas sobretudo em periódicos agronômicos pouco indexados no PubMed, como *Crop Science*, *Grass and Forage Science* e *Euphytica*. A próxima busca deve usar a web ou o Google Acadêmico.

## 4. Convergências entre fontes (métodos registrados mais de uma vez)

Estes itens não são duplicatas: são versões do mesmo método em fontes diferentes. Convém usá-los juntos na aula ou no artigo.

- **Resposta à seleção:** MET-0011 (Lush, GBF-067/015/050), MET-0030 (GBF-041), MET-0052 (forma correta com controle parental, GBF-029) e MET-0061 (por unidade de tempo, GBF-047/035). A sequência leva da equação clássica à equação do melhorista (MET-0017 e MET-0043).
- **Herdabilidade:** MET-0003 (componentes de variância, GBF-063), MET-0018 (média multilocal), MET-0055 (generalizada, de Cullis) e MET-0072 (intervalo de confiança exato de Knapp).
- **Eficiência da seleção assistida:** MET-0014 (GBF-067) e MET-0032 (GBF-011), ambos derivados de Lande & Thompson.
- **Recuperação do genitor recorrente:** MET-0033 (GBF-011) e MET-0064 (GBF-056/044).
- **Ganho genético realizado:** MET-0024, MET-0046 e MET-0050 (estudos ERA, regressão no ano e RRGG).

## 5. Pendências que não dependem de novas leituras

1. Conferir os DOIs e licenças marcados como "a confirmar" nos relatórios L03–L09. São 104 recursos visuais RA, cuja licença não importa para uso como referência autoral, e os RP com licença ainda não impressa no PDF.
2. ~~Leitura do restante dos livros do L08~~: concluída em 07/12/2026 (L08-txt).
3. Resolver em aula ou artigo as divergências registradas no L08-txt: Syn 2 em autotetraploides (CON-0197: Acquaah × Tysdal/Stoskopf) e status de *Brachiaria deflexa* (CON-0172: introdução × Portères).
4. Conferir na literatura recente os números básicos e citótipos da Tabela 20.1 de Poehlman (CON-0196) antes de reproduzi-la.
5. Decidir se os temas propostos 21 e 22 viram núcleos oficiais.
