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
| `03_produtos/indice_tematico.md` | Índice navegável dos temas 01–22: obras, CON, MET, VIS e CAS (gerado) |
| `03_produtos/aplicacao_aulas_palestras.md` | Produto 8: tema → G/PG/palestra (gerado) |
| `03_produtos/aplicacao_artigos.md` | Produto 9: seção do artigo → tema, com controvérsias (gerado) |
| `03_produtos/recorte_forrageiras.md` | Tudo o que a base oferece sobre forrageiras (gerado) |
| `03_produtos/referencias_por_tema.md` | Produto 10 por tema (gerado) |
| `03_produtos/cobertura_tematica.csv` | Contagens por tema e banco (gerado) |
| `03_produtos/lacunas_e_prioridades.md` | Lacunas, prioridades e referências para fechá-las (redigido) |

Os arquivos marcados "gerado" vêm de `python3 -I tools/gerar_visoes.py <raiz_gbfor>`. Edite os bancos e rode o script de novo; não edite esses arquivos à mão.

## Núcleos temáticos

01 História e fundamentos · 02 Genética clássica e molecular · 03 Populações, evolução e domesticação · 04 Genética quantitativa e biometria · 05 Recursos genéticos · 06 Sistemas reprodutivos, poliploidia e apomixia · 07 Métodos clássicos · 08 Hibridação, heterose e capacidade de combinação · 09 Experimentação · 10 Parâmetros genéticos e ganhos · 11 Multicaracteres, índices e ideótipos · 12 G×A, adaptabilidade, estabilidade (e enviromics, proposto) · 13 Modelos mistos, REML e BLUP · 14 Marcadores e mapeamento · 15 GWAS, seleção e predição genômica · 16 Fenotipagem, fenômica e IA · 17 Biotecnologia e edição gênica · 18 Estresses bióticos e abióticos · 19 Forrageiras (etiquetas 19a gramíneas tropicais apomíticas, 19b leguminosas, 19c temperadas, 19d avaliação animal/pastejo) · 20 Cultivares, sementes e impacto · **21 Perenes, florestais e nativas (proposto)** · **22 Estratégia e gestão de programas (proposto)**

## Vocabulários controlados dos bancos

- **Nível de uso** (`Uso_ensino`, `Nivel`): `G`, `PG`, `palestra`, `artigo`, `divulgacao`. As abreviações `P` e `D` foram normalizadas na consolidação.
- **Uso do recurso visual:** `reproduzivel_com_atribuicao` (RP), `reproduzivel_sem_modificacao` (RND, CC BY-NC-ND), `referencia_para_autoral` (RA) e `adaptar` (AD).
- **Natureza da afirmação (CON):** `experimental`, `interpretacao`, `hipotese`, `simulacao`, `revisao`, `definicao`, `teoria` e `normativo`.

## Códigos de qualificação

CLA obra clássica · SEM seminal · REV revisão · MET metodológico · EXP experimental · DID alto potencial didático · CAS estudo de caso · EDO estado do conhecimento/perspectiva · FOR relevante para forrageiras · HIS histórico · EDT editorial
