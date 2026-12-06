# GBFOR — Base de conhecimento em Melhoramento Genético de Plantas

Base cumulativa construída a partir do acervo do Google Drive (pasta "Melhoramento") para apoiar ensino, pesquisa e produção científica, com prioridade para plantas forrageiras, perenes e nativas.

## Regras de uso

- **ID permanente:** `GBF-NNN`, um por obra, que nunca é reutilizado nem renumerado. Novas obras recebem o próximo número livre. Versões, traduções e derivados de uma obra recebem o sufixo `-PT`, `-v2` etc. em `arquivos_drive.csv`.
- **Status de leitura** (coluna `Status` da matriz): `Identificado` → `Lido parcialmente (seções)` → `Lido integralmente (lote LXX, data)`. Só documentos com status "Lido integralmente" alimentam afirmações específicas.
- **Fontes:** toda entrada dos bancos traz `Fonte_ID` + página. Nada é registrado sem verificação no documento.
- **DOI_origem:** `documento` (lido no PDF), `Crossref (confirmar no PDF)` ou `não localizado`.
- **CSV:** UTF-8 com BOM e separador `;` (abre direto no Excel em português).

## Estrutura

| Pasta/arquivo | Conteúdo |
|---|---|
| `00_inventario/matriz_bibliografica.csv/.xlsx` | 1 linha por obra: referência, DOI, tipo, temas, qualificação, prioridades, páginas, acesso |
| `00_inventario/arquivos_drive.csv` | 1 linha por arquivo do Drive, com versões e links |
| `00_inventario/distribuicao_tematica.csv` | Contagem de obras por núcleo temático |
| `01_fichas/` | Fichas de leitura integral (`_MODELO_FICHA.md`) |
| `02_bancos/conceitos_evidencias.csv` | Conceitos e evidências, distinguindo dado experimental, interpretação e hipótese |
| `02_bancos/recursos_visuais.csv` | Figuras, tabelas, boxes e esquemas com página, licença e uso permitido |
| `02_bancos/metodos_equacoes.csv` | Modelos e equações (LaTeX), pressupostos, interpretação e software |
| `02_bancos/exemplos_casos.csv` | Estudos de caso com valores e página |
| `02_bancos/referencias_recomendadas.csv` | Obras fora do acervo que preenchem lacunas |
| `03_produtos/` | Aulas, palestras e textos gerados a partir da base |

## Núcleos temáticos

01 História e fundamentos · 02 Genética clássica e molecular · 03 Populações, evolução e domesticação · 04 Genética quantitativa e biometria · 05 Recursos genéticos · 06 Sistemas reprodutivos, poliploidia e apomixia · 07 Métodos clássicos · 08 Hibridação, heterose e capacidade de combinação · 09 Experimentação · 10 Parâmetros genéticos e ganhos · 11 Multicaracteres, índices e ideótipos · 12 G×A, adaptabilidade, estabilidade (e enviromics, proposto) · 13 Modelos mistos, REML e BLUP · 14 Marcadores e mapeamento · 15 GWAS, seleção e predição genômica · 16 Fenotipagem, fenômica e IA · 17 Biotecnologia e edição gênica · 18 Estresses bióticos e abióticos · 19 Forrageiras (etiquetas 19a gramíneas tropicais apomíticas, 19b leguminosas, 19c temperadas, 19d avaliação animal/pastejo) · 20 Cultivares, sementes e impacto · **21 Perenes, florestais e nativas (proposto)** · **22 Estratégia e gestão de programas (proposto)**

## Códigos de qualificação

CLA obra clássica · SEM seminal · REV revisão · MET metodológico · EXP experimental · DID alto potencial didático · CAS estudo de caso · EDO estado do conhecimento/perspectiva · FOR relevante para forrageiras · HIS histórico · EDT editorial
