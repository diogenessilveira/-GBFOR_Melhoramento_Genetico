# GBFOR — Etapa 01: Reconhecimento e inventário do acervo

**Data:** 06/12/2026 · **Pasta:** Google Drive "Melhoramento" (`1G2yGdUy6Y_tyMsFe7-W2TxQcxFuF9ohi`)
**Natureza desta etapa:** reconhecimento. Nenhum documento foi lido integralmente. A identificação usou metadados do Drive, a primeira página de cada arquivo (texto extraído) e a API Crossref para completar DOIs. Contagens de páginas, figuras e tabelas vêm de processamento automático dos PDFs e têm valor indicativo.

---

## 1. Diagnóstico geral

| Indicador | Valor |
|---|---|
| Arquivos na pasta | **71** (todos na raiz; **nenhuma subpasta**) |
| Obras distintas (IDs permanentes) | **69** (GBF-001 a GBF-069) |
| Arquivos baixados e processados localmente | 66 (64 PDFs + 2 DOCX) |
| Arquivos não baixáveis pelo conector (>10 MB) | 5 livros (GBF-002, 004, 006, 007, 022) |
| Páginas nos 64 PDFs processados | ≈ 1.162 (sem contar os 5 livros) |
| Idioma | 60 em inglês, 9 em português |
| Período | 1964–2026; 38 obras de 2020 em diante, 17 de 2010–2019, 14 anteriores a 2010 |
| DOI confirmado no próprio documento | 47 (46 + 1 registro Zenodo) |
| DOI só via Crossref (confirmar no PDF) | 10 |
| Sem DOI localizado | 12 (livros, teses, anais, capítulos nacionais, Valle 2009, Khaipho-Burch 2023) |
| Com indicação de acesso aberto/Creative Commons no PDF | 29 |

**Perfil do acervo.** O acervo é compacto e bem curado: predominam revisões e perspectivas recentes (2020–2026) de periódicos centrais (Crop Science, CBAB, Frontiers in Plant Science, TPS, TAG, Annual Review of Genetics, Nature, Heredity), complementadas por um núcleo clássico (Allard 1964–1999, Harlan, Poehlman & Sleper, Stoskopf) e pela escola brasileira de biometria (Ramalho, Cruz, Resende, Fritsche-Neto). É um acervo mais forte para **fundamentos, história e o panorama contemporâneo (genômica/predição)** do que para métodos aplicados detalhados. As lacunas mais sensíveis para o GBFOR estão em apomixia/poliploidia, índices de seleção, G×A e fenômica, que aparecem quase só como temas secundários (seção 4).

## 2. Tipologia documental

| Tipo | n | Observação |
|---|---|---|
| Artigos | 53 | 28 revisões (incluindo revisão/interpretação e revisão em simpósio), 7 perspectivas/opiniões/notas, 3 comentários/cartas, 3 editoriais e 12 originais (experimentais, metodológicos ou estudos de caso) |
| Capítulos | 7 | 2 em séries de revisão (Advances in Agronomy; Plant Breeding Reviews), 5 em livros |
| Livros | 5 | 3 livros-texto autorais (Harlan 1992; Stoskopf 1993; Poehlman & Sleper 1995) e 2 coletâneas (Harlan et al. 1976; Al-Khayri et al. 2015) |
| Teses e dissertações | 3 | Nardino (tese 2015 e dissertação 2013, obras distintas); Pulcinelli (dissertação 1992) |
| Anais | 1 | Quesenberry 2007 |

## 3. Duplicidades, versões e inconsistências

Não há duplicatas exatas. Foram identificadas **duas relações de versão** e algumas inconsistências de nome:

- **GBF-012 Quesenberry 2007:** PDF original (EN) e `2007 - QUENSENBERRY.docx`, uma tradução quase integral para o português (≈2,7 mil palavras contra ≈3,1 mil no original).
- **GBF-064 Caradus 2024:** PDF original (EN, 50 p.) e `2024 - CARADUS.docx`. O DOCX **não é uma tradução integral**: reúne a tradução parcial das seções iniciais de Caradus (introdução, história, métodos, seleção fenotípica) e seções traduzidas de **Cruz et al. 2021 (GBF-041)**, sob o título "CRUZ 2021". Foi tratado como material derivado (notas de estudo) e vinculado às duas obras.
- **Nardino 2013 × 2015:** dissertação e tese do mesmo autor, **obras distintas** (dialelo parcial em milho × biometria no pré-melhoramento de milho).
- **Ano no nome do arquivo diferente do documento:** Poehlman (arquivo "1999"; 4ª ed. © 1995), Stoskopf (arquivo "1994"; 1ª publ. 1993), Bernardo "Outliers" (arquivo "2021"; publicado em 2022).
- **Grafia do nome:** "SERRES" corresponde a **Bailey-Serres** et al. 2019; "QUENSENBERRY" corresponde a **Quesenberry**.
- **Cópias do ResearchGate** (com página de capa): GBF-034, 043, 056. Para citação, usar os dados da editora.
- **Turner-Hissong et al. 2020:** existe preprint, mas o PDF do acervo é a versão publicada (DOI 10.1016/j.pbi.2020.03.003 no documento).

## 4. Distribuição temática preliminar (20 núcleos + 2 propostos)

A classificação é **preliminar**, baseada em título, resumo e primeira página. Cada obra recebeu de 1 a 6 temas; o primeiro é o principal.

| Cód. | Núcleo | Tema principal | Qualquer tema |
|---|---|---|---|
| 01 | História e fundamentos | 11 | 19 |
| 02 | Genética clássica e molecular | 4 | 8 |
| 03 | Genética de populações, evolução e domesticação | 5 | 10 |
| 04 | Genética quantitativa e biometria | 10 | 18 |
| 05 | Recursos genéticos e germoplasma | 5 | 13 |
| 06 | Sistemas reprodutivos, poliploidia e apomixia | 1 | 6 |
| 07 | Métodos clássicos de melhoramento | 4 | 18 |
| 08 | Hibridação, heterose e capacidade de combinação | 2 | 7 |
| 09 | Experimentação e avaliação de genótipos | 3 | 9 |
| 10 | Parâmetros genéticos e ganhos de seleção | 3 | 13 |
| 11 | Seleção multicaracteres, índices e ideótipos | 0 | 5 |
| 12 | Interação G×A, adaptabilidade e estabilidade | 0 | 9 |
| 13 | Modelos mistos, REML e BLUP | 0 | 9 |
| 14 | Marcadores moleculares e mapeamento | 5 | 16 |
| 15 | GWAS, seleção e predição genômica | 4 | 19 |
| 16 | Fenotipagem, fenômica e IA | 0 | 5 |
| 17 | Biotecnologia e edição gênica | 1 | 6 |
| 18 | Estresses bióticos e abióticos | 2 | 8 |
| 19 | Melhoramento de forrageiras | 5 | 6 |
| 20 | Cultivares, sementes e impacto | 2 | 16 |
| 21* | Espécies perenes, florestais e nativas | 1 | 4 |
| 22* | Estratégia e gestão de programas | 1 | 5 |

\* núcleos propostos (seção 6).

**Leitura do quadro.** Os núcleos 01, 04, 07, 14, 15 e 20 estão bem cobertos. Os núcleos 11, 12, 13 e 16 não têm **nenhuma** obra dedicada como tema principal; aparecem só dentro de revisões amplas. O núcleo 06 tem uma única obra com tema principal e o 19 tem cinco, o que é pouco para a área prioritária do GBFOR. Para forrageiras, o acervo tem boas visões gerais (Valle 2009; Bouton 2023; Pereira 2018; Quesenberry 2007) e um único estudo metodológico aplicado (Ragalzi 2023, análise espacial em forrageira apomítica). Faltam trabalhos sobre apomixia, poliploidia, seleção em perenes e avaliação sob pastejo.

## 5. Fontes potencialmente prioritárias (qualificação preliminar)

**Obras clássicas e seminais:** Allard & Hansche 1964 (GBF-001); Allard 1990, 1996, 1999 (GBF-003, 008, 009); Harlan 1992 *Crops and Man* (GBF-004); Stoskopf 1993 (GBF-006); Poehlman & Sleper 1995 (GBF-007).

**Revisões abrangentes com alto potencial didático:** Hallauer 2011 (015); Breseghello & Coelho 2013 (019); Bernardo 2020 *Reinventing quantitative genetics* (032); Bernardo 2021 *Predictive breeding in maize* (039); Cruz et al. 2021 (041); Yan 2021 (050); Sussmilch et al. 2022 *Mendel* (055); Ramalho et al. 2025 *160 anos de Mendel* (067); Caradus 2024 (064, 50 p.).

**Estado do conhecimento (genômica, predição, futuro):** Wallace et al. 2018 *Breeding 4.0* (030); Bailey-Serres et al. 2019 (031); Crossa et al. 2021 *triângulo genômica-fenômica-enviromics* (040); Varshney et al. 2021 (049); Bassi et al. 2023 *2050* (058); Fritsche-Neto et al. 2025 *Prediction-based breeding* (066).

**Metodológicos:** Resende & Alves 2022 *acurácia × significância* (053); Santos et al. 2024 *grid-plot × p-rep* (065); Ragalzi et al. 2023 *análise espacial* (063); Cooper et al. 2020 *ganho × gap* (034); van Ginkel & Ortiz 2018 *HELP* (029); Bernardo 2022 *outliers* (051).

**Forrageiras, espécies nativas e perenes:** Valle et al. 2009 (014); Bouton 2023 (059); Pereira et al. 2018 (028); Quesenberry 2007 (012); Ragalzi et al. 2023 (063); Clement 2001 (010); Castro et al. 2016 e Resende & Alves 2021 sobre eucalipto (025, 046), como modelos de biometria em perenes.

**Estudos de caso:** Maranna et al. 2021 *soja* (042); Oberson et al. 2026 *ensaios participativos em larga escala* (068); Trethowan et al. 2007 *Revolução Verde no trigo* (013).

**Baixa prioridade (leitura rápida):** os editoriais GBF-037, 060 e 061; os comentários 052 e 062; a carta de software 033; e Sarun 2026 (069), uma revisão curta (6 p.) em periódico de baixa visibilidade, cuja qualidade ainda precisa ser avaliada.

## 6. Avaliação dos 20 núcleos temáticos

Os 20 núcleos são adequados e cobrem o escopo. Recomendo **ajustes mínimos**, sem aumentar a burocracia:

1. **Criar o núcleo 21, Espécies perenes, florestais e nativas.** A instrução do projeto prioriza perenes e nativas, mas nenhum núcleo as abriga. Hoje essas obras ficam dispersas (Clement; eucalipto; maracujá). A biometria de perenes (medidas repetidas, seleção precoce, BLUP individual) transfere-se diretamente para forrageiras perenes.
2. **Criar o núcleo 22, Estratégia e gestão de programas de melhoramento** (equação do melhorista, otimização de *pipelines*, setor público × privado, melhoramento participativo, programas orientados por predição). Cinco obras do acervo tratam disso centralmente (Shelton, Cooper, Bassi, Fritsche-Neto e Oberson) e hoje ficam forçadas em 20 ou 15.
3. **Ampliar o núcleo 12** para "Interação G×A, adaptabilidade, estabilidade e **enviromics**" (Crossa 2021; Fritsche-Neto 2025).
4. **Subdividir o núcleo 19 por etiquetas, sem criar novos núcleos:** 19a gramíneas tropicais apomíticas; 19b leguminosas forrageiras; 19c forrageiras temperadas; 19d avaliação animal/pastejo e qualidade de forragem.
5. **Manter o núcleo 06 único**, mas marcar sistematicamente "apomixia" e "poliploidia" como palavras-chave, porque essa é a lacuna mais crítica do acervo frente ao foco do GBFOR.

## 7. Prioridades para recuperação de recursos visuais, equações e exemplos

A estimativa usa a maior figura ou tabela citada no texto extraído e o tipo de documento. **Nenhuma figura foi inspecionada visualmente ainda.**

| Prioridade | Documentos | O que se espera recuperar |
|---|---|---|
| **Figuras conceituais** | 030 Wallace (~5 fig.), 031 Bailey-Serres (3 fig. + box), 040 Crossa, 049 Varshney (2 fig. + 5 boxes), 055 Sussmilch (3 fig.), 036 Liu (~5 fig.), 048 Swarup (~5 fig.), 066 Fritsche-Neto (~5 fig.), 019 Breseghello (~3 fig.) | Esquemas de *Breeding 1.0–4.0*, triângulo genômica-fenômica-enviromics, fluxos de GAB, genes de Mendel |
| **Gráficos de resultados/dados** | 034 Cooper (~11 fig.), 042 Maranna (~7 fig., 8 tab.), 026 Khoury (4 mapas), 045 Ramalho 2021 (4 fig.), 027 Shelton (6 fig., 11 tab.), 063 Ragalzi (4 fig., 3 tab.), 001 Allard 1964 (~16 fig., 11 tab.) | Ganho genético, mapas de origem de culturas, evolução do melhoramento no Brasil, superfícies espaciais em forrageiras |
| **Equações e modelos** | 053 Resende & Alves 2022 (10 tab., muitas expressões), 050 Yan 2021 (9 fig., 4 tab., equações), 041 Cruz 2021, 046 Resende & Alves 2021, 032 Bernardo 2020, 047 Sinha (equação do melhorista), 024 e 020 Nardino | Acurácia, herdabilidade, BLUP, equação do melhorista, modelos dialélicos |
| **Tabelas comparativas e exemplos didáticos** | 010 Clement (8 tab.), 064 Caradus (6 tab.), 005 Pulcinelli (16 tab.), 021 Valentini (segregação em hexaploide) | Comparação de métodos; exemplos de herança |
| **Livros (alto potencial, acesso pendente)** | 004 Harlan, 006 Stoskopf, 007 Poehlman & Sleper, 022 Al-Khayri | Esquemas clássicos de métodos e cruzamentos, figuras históricas |

**Reprodução.** Há 29 documentos com indicação de licença Creative Commons ou acesso aberto. Mesmo nesses casos, cada figura deve ser conferida, porque figuras de terceiros podem ter restrições próprias. Nos demais documentos, o padrão será "referência para representação autoral".

## 8. Estratégia de leitura integral e progressiva

**Recursos computacionais verificados nesta etapa:**
- O conector do Drive baixa arquivos de até 10 MB. Esses arquivos foram processados localmente com `pdftotext` (texto por página, o que permite citar páginas), `pdfimages` e renderização de páginas, o que permite **ver** cada figura antes de registrá-la. Esse é o fluxo recomendado para os artigos.
- Os 5 livros acima de 10 MB precisam de outra via: (a) o usuário divide os PDFs por capítulo no Drive; ou (b) acesso a uma pasta sincronizada do Google Drive no computador do usuário (a ferramenta de pastas do dispositivo está disponível nesta conversa e aceita arquivos de até 400 MB); ou (c) leitura apenas textual via conector, que pode vir truncada e sem figuras.

**Unidade de trabalho:** lotes de 7 a 9 documentos (≈110–160 páginas). Cada documento gera uma ficha em `01_fichas/GBF-XXX.md` e registros nos quatro bancos. Ao final de cada lote, a matriz é atualizada (status, temas revistos, DOIs confirmados) e um relatório curto é produzido.

| Lote | Foco | Documentos | Páginas |
|---|---|---|---|
| **L01** | **Forrageiras e espécies nativas** (área prioritária) | 014, 059, 012, 028, 063, 064, 010 | ≈114 |
| L02 | História e fundamentos | 015, 023, 067, 055, 009, 045, 019, 050 | ≈122 |
| L03 | Genética quantitativa, biometria e modelos mistos | 032, 041, 011, 053, 046, 025, 039, 001 | ≈159 |
| L04 | Genômica, predição e futuro do melhoramento | 030, 049, 040, 066, 058, 031, 048 | ≈112 |
| L05 | Experimentação, G×A, métodos e estudos de caso | 065, 051, 034, 029, 016, 042, 068, 054, 013 | ≈132 |
| L06 | Recursos genéticos, evolução e genética molecular | 008, 003, 026, 038, 043, 044, 035, 056, 047, 036, 021, 018 | ≈164 |
| L07 | Teses e dissertações (resumo, métodos, tabelas e modelos) | 020, 024, 005 | ≈283 |
| L08 | Livros, por capítulo e sob demanda | 004, 006, 007, 022, 002 | acesso pendente |
| L09 | Leitura rápida (editoriais, comentários, cartas) | 037, 060, 061, 062, 052, 027, 017, 057, 033, 069 | ≈76 |

Os lotes podem ser reordenados conforme a demanda de aulas ou artigos. Por exemplo, uma aula de BLUP antecipa o L03.

## 9. Estrutura integrada proposta para a base

Princípio: **uma ficha por documento e quatro bancos transversais**. As aplicações em ensino e artigos são colunas dos próprios bancos, e não matrizes separadas, para evitar redundância.

```
gbfor/
├── RELATORIO_ETAPA01.md          ← este relatório (um por etapa/lote)
├── README.md                      ← regras, códigos e esquema
├── 00_inventario/
│   ├── matriz_bibliografica.csv/.xlsx  ← 1 linha por obra (ID permanente GBF-NNN)
│   ├── arquivos_drive.csv         ← 1 linha por arquivo (versões, links)
│   └── distribuicao_tematica.csv
├── 01_fichas/GBF-NNN.md           ← leitura integral (modelo em _MODELO_FICHA.md)
├── 02_bancos/
│   ├── conceitos_evidencias.csv   ← conceitos + evidências (experimental × interpretação)
│   ├── recursos_visuais.csv       ← figuras/tabelas/boxes com página e licença
│   ├── metodos_equacoes.csv       ← modelos em LaTeX, pressupostos, interpretação
│   ├── exemplos_casos.csv         ← estudos de caso com valores e página
│   └── referencias_recomendadas.csv ← lacunas: obras fora do acervo
└── 03_produtos/                   ← aulas, palestras, artigos gerados a partir da base
```

Correspondência com os produtos pedidos: referências fundamentais = matriz (coluna Qualificação) + `referencias_recomendadas`; conceitos e evidências = `conceitos_evidencias`; figuras, esquemas e tabelas = `recursos_visuais`; métodos e equações = `metodos_equacoes`; exemplos = `exemplos_casos`; aplicações em aulas, palestras e artigos = colunas `Uso_ensino`/`Uso_artigo`/`Nivel` em cada banco e seção 9 das fichas.

## 10. Lacunas do acervo e referências complementares

O arquivo `02_bancos/referencias_recomendadas.csv` lista 24 obras **fora do acervo** que preencheriam as lacunas identificadas: fundamentos de genética quantitativa (Fisher 1918; Falconer & Mackay; Lynch & Walsh), índices (Smith 1936; Hazel 1943), dialelos (Griffing 1956), G×A (Finlay & Wilkinson 1963; Eberhart & Russell 1966; GGE biplot), REML/BLUP (Patterson & Thompson 1971; Henderson 1975; Piepho et al. 2008; Selegen), seleção genômica (Meuwissen et al. 2001) e forrageiras (Miles 2007 sobre apomixia; Casler & Brummer 2008; Boller et al. 2010). **Os dados bibliográficos dessa lista vêm do conhecimento prévio e devem ser conferidos antes de qualquer citação.**

## 11. Limitações desta etapa

- Nenhum documento foi lido integralmente. Temas, qualificação e prioridades são **preliminares**.
- Os 5 livros (>10 MB) foram identificados só pela primeira página indexada pelo Drive. Páginas, sumário e figuras não foram verificados.
- As contagens de figuras e tabelas são automáticas e indicativas: podem incluir menções a figuras de outros trabalhos ou deixar de captar legendas fora do padrão.
- Dez DOIs vêm do Crossref e não foram confirmados no PDF. Doze obras estão sem DOI.
- Dois PDFs são digitalizações com OCR (Allard 1964; Pulcinelli 1992), e a extração de texto e equações será imperfeita.
- Não foram verificadas as obras às quais pertencem dois capítulos: GBF-043 (Meena et al., Elsevier) e GBF-046 (Resende & Alves, livro sobre eucalipto).

## 12. Arquivos produzidos

- `00_inventario/matriz_bibliografica.csv` e `.xlsx` (abas Matriz, Arquivos, Temas, Legenda): 69 obras e 24 campos
- `00_inventario/arquivos_drive.csv`: 71 arquivos, com papel (original/versão) e links
- `00_inventario/distribuicao_tematica.csv`
- `01_fichas/_MODELO_FICHA.md`
- `02_bancos/`: quatro bancos com cabeçalhos definidos (vazios até a Etapa 02) e `referencias_recomendadas.csv` (24 itens)
- `README.md`
- `RELATORIO_ETAPA01.md` (este arquivo)

## 13. Comando para iniciar a próxima etapa

> **Continue — ETAPA 02, Lote L01 (Forrageiras e espécies nativas): leitura integral de GBF-014, GBF-059, GBF-012, GBF-028, GBF-063, GBF-064 e GBF-010, com fichas, registro de figuras, tabelas e equações com página, e atualização da matriz.**
