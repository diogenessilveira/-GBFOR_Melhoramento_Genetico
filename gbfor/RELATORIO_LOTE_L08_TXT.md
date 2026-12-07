# Relatório do lote L08-txt: leitura integral dos cinco livros grandes

Data: 07/12/2026. Fonte: os cinco arquivos .txt com o texto completo dos livros, enviados pelo usuário no chat do projeto. Eles substituem a leitura parcial feita pelo conector do Drive (ver `RELATORIO_LOTE_L08_PARCIAL.md`).

## 1. Documentos examinados

| ID | Obra | Edição conferida no texto | Como foi lido |
|---|---|---|---|
| GBF-004 | Harlan, *Crops and Man*, 2ª ed. | 1992, ASA/CSSA | pp. 1–243 inteiras. Caps. 5–7 por extenso, os demais por parágrafo com os trechos de interesse por extenso. A lista de referências (pp. 245–262) não veio no .txt. |
| GBF-002 | Harlan, de Wet & Stemler (eds.), *Origins of African Plant Domestication* | 1976, Mouton | Introdução e 17 capítulos. Portères, de Wet et al. e Harlan & Stemler por extenso; os de arqueologia, por parágrafo, com resumos e conclusões por extenso. |
| GBF-006 | Stoskopf, Tomes & Christie, *Plant Breeding: Theory and Practice* | **1993**, Westview (o arquivo diz 1994; a matriz já estava certa) | Caps. 1–2, 15, 20 e as seções sobre ganho, autotetraploides e perenes (caps. 5, 12, 16) por extenso. Os demais por seção e legenda. |
| GBF-007 | Poehlman & Sleper, *Breeding Field Crops*, 4ª ed. | **1995**, Iowa State Univ. Press (o arquivo diz 1999, ano que não aparece no texto; a matriz já estava certa) | Caps. 1–4 e 20 por extenso. Os demais por seção. |
| GBF-022 | Al-Khayri, Jain & Johnson (eds.), *Advances in Plant Breeding Strategies*, v. 1 | 2015, Springer | Caps. 1–2 já lidos. Nos caps. 3–21, resumo e conclusões por extenso e busca dirigida no texto todo. O cap. 5 (Acquaah) foi lido por extenso nas partes sobre apomixia, sintéticas e poliploidia. |

Nenhuma correção de edição foi necessária na matriz.

## 2. Principais conhecimentos recuperados

- **Pools gênicos GP-1/GP-2/GP-3** (Harlan & de Wet 1971, *Taxon* 20:509–517; a referência foi conferida em GBF-002), com pools separados por ploidia natural e a categoria "clone" para apomíticas (GBF-004, pp. 106–113).
- **Seleção automática e síndrome de domesticação** (Tabela 6-1). Ponto central para forrageiras: na domesticação de gramíneas nativas os caracteres críticos foram de **semente e plântula**, com 600–700 kg/ha de semente (GBF-004, pp. 129–131).
- ***Brachiaria deflexa*** cultivada para grão no Futa-Jalon, com rendimento 2–3 vezes o do fonio, mas sem status de cultígeno segundo Portères (GBF-002, pp. 427–429). Há divergência interna no livro sobre isso (CON-0172).
- **Capim-massambará** originado provavelmente de *S. halepense* × sorgos africanos por hibridação interploidia (GBF-002, pp. 460–461).
- **Cultivares sintéticas em forrageiras**: policruzamento, fórmula de Wright (MET-0088) e número ótimo de genitores (GBF-006, cap. 15). Strain building de Jenkin, avaliação S1 e cultivar composta (GBF-007, cap. 20).
- **Seleção recorrente em perenes**: em trevo-de-cheiro, +52% com dois ciclos de seleção S1 contra +11% com quatro ciclos de seleção massal (GBF-006, pp. 335–336).
- **Apomixia aplicada**: capim-buffel (planta sexual de 1958, segregações 13:3 e 3:5), *Poa* Bonnieblue e Adelphi, transferência de *P. squamulatum* para o milheto (GBF-006, cap. 20). Tabela 20.1 com o modo de reprodução de cerca de 45 forrageiras (GBF-007, p. 389). Herdabilidade ampla para apomíticas (GBF-007, pp. 75–76).
- **Divergência registrada** sobre a perda de vigor da Syn 2 em autotetraploides: Acquaah (GBF-022, p. 145) contra Tysdal/Stoskopf (GBF-006, p. 312), em CON-0197.

## 3. Erros encontrados nos livros

- **GBF-006, p. 129:** o exemplo de herdabilidade realizada usa 2.165 g no cálculo, embora o texto diga 2.100 g.
- **GBF-006, p. 431:** a legenda da Fig. 20.6 é contraditória.
- **GBF-006, p. 433:** o modelo de dois genes da apomixia do capim-buffel está superado.
- **GBF-006:** a referência Dujardin & Hanna 1985b tem ano ou volume inconsistente.
- **GBF-007, p. 68:** a Fig. 4.5 diz 94,45% onde o correto é 95,45%.

Esses erros se somam aos já registrados no L08 parcial (aposporia em GBF-006, p. 44).

## 4. Produtos gerados

- **Fichas completas**, com o rótulo "FICHA PARCIAL" removido: `01_fichas/GBF-002.md`, `GBF-004.md`, `GBF-006.md`, `GBF-007.md` e `GBF-022.md`.
- **Bancos:**

  | Banco | Itens novos | IDs |
  |---|---|---|
  | Conceitos e evidências | 44 | CON-0158 a CON-0201 |
  | Métodos e equações | 3 | MET-0088 a MET-0090 |
  | Recursos visuais | 26 | VIS-0216 a VIS-0241 |
  | Casos | 13 | CAS-0072 a CAS-0084, 12 deles forrageiros |

- **Registro e matriz:** cinco linhas novas no registro de leitura (lote L08-txt), com status, temas e qualificação atualizados na matriz (csv e xlsx).
- **Visões regeneradas:** índice temático, recorte de forrageiras (agora com 15 obras, 53 CON, 7 MET, 30 VIS e 25 CAS), matrizes de aplicação, referências por tema e cobertura temática.
- **`03_produtos/lacunas_e_prioridades.md` atualizado:** acervo 100% lido e lacunas 06 e 19b revistas.

## 5. Recursos visuais de maior valor

| Recurso | Conteúdo | Origem |
|---|---|---|
| VIS-0216 | Esquema dos pools gênicos | GBF-004, Fig. 5-1, p. 109 |
| VIS-0219 | Síndromes de adaptação | GBF-004, Tab. 6-1, p. 118 |
| VIS-0225 | Raças e mapas do sorgo | GBF-002, pp. 466–477 |
| VIS-0229 | Fluxograma de sintética | GBF-006 |
| VIS-0231 | Cultivar apomítico de capim-buffel | GBF-006, Fig. 20.6 |
| VIS-0235 | Modo de reprodução de forrageiras | GBF-007, Tab. 20.1 |
| VIS-0239 | Comparação de marcadores | GBF-022, Tab. 15.1 |

Todos estão sob direitos autorais e servem de referência para redesenho autoral; as Tabelas 6-1, 20.1 e 15.1 podem ser adaptadas.

## 6. Pendências e próxima unidade

- O acervo atual está todo lido. A próxima unidade de trabalho é a **busca de referências para as lacunas 4, 5, 6, 7 e 9** (seção 3.3 de `lacunas_e_prioridades.md`) e a **leitura das referências de apomixia já verificadas** (Conner 2015, Worthington 2016/2019), que atualizam o modelo genético ensinado pelos livros-texto.
- Opcional: se o usuário quiser os periódicos das referências do Harlan 1992, será preciso enviar as pp. 245–262, que não vieram no .txt.
