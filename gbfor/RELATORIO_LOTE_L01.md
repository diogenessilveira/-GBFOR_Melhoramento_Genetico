# GBFOR — Relatório do Lote L01: forrageiras e espécies nativas

**Data:** 06/12/2026 · **Etapa:** 02 (leitura, classificação e análise) · **Lote anterior:** Etapa 01 (inventário) · **Próximo lote:** L02, História e fundamentos

## 1. Documentos examinados (7 de 69)

| ID | Referência curta | Págs. | Leitura | Ficha |
|---|---|---|---|---|
| GBF-014 | Valle, Jank & Resende (2009), *Rev. Ceres* 56:460–472 | 13 | Integral | `01_fichas/GBF-014.md` |
| GBF-059 | Bouton (2023), *Grassland Research* 2:97–105 | 9 | Integral | `01_fichas/GBF-059.md` |
| GBF-012 | Quesenberry (2007), Proc. SPFCIC | 6 | Integral (PDF; .docx conferido) | `01_fichas/GBF-012.md` |
| GBF-028 | Pereira et al. (2018), *CBAB* 18:314–319 | 6 | Integral | `01_fichas/GBF-028.md` |
| GBF-063 | Ragalzi et al. (2023), *Euphytica* 219:58 | 12 | Integral, exceto a lista de referências | `01_fichas/GBF-063.md` |
| GBF-010 | Clement (2001), cap. em Nass et al. (Eds.) | 17 | Integral (versão do autor) | `01_fichas/GBF-010.md` |
| GBF-064 | Caradus (2024), *NZJAR* 67:621–669 | 50 | Corpo integral (p. 621–648); referências não lidas item a item | `01_fichas/GBF-064.md` |

Os outros 62 documentos continuam no status "identificado", sem leitura integral.

## 2. Principais conhecimentos recuperados

1. **O modelo brasileiro de melhoramento de forrageiras apomíticas** (GBF-014) segue uma sequência clara. Primeiro vem a seleção na variabilidade natural de coleções, por exemplo a coleção ORSTOM de *P. maximum* com 426 acessos apomíticos e 417 plantas sexuais. Depois vêm a hibridação sexual (tetraploidizada com colchicina) × apomítico, a avaliação em fases com afunilamento e o teste final sob pastejo. A herança da apomixia é simples e dominante e segrega 1:1. Os cultivares resultantes cobrem dezenas de milhões de hectares.
2. **Há uma tensão entre genômica e seleção convencional em forrageiras.** Bouton (GBF-059) é cético: estima a seleção convencional em ≈0,5% ao ano, sem citar fonte, e afirma não conhecer nenhuma cultivar forrageira obtida diretamente por genômica. Pereira et al. (GBF-028) propõem uma agenda genômica para as tropicais, com a redução do ciclo como principal vantagem. Os dois textos são opinião ou agenda e nenhum traz evidência empírica. Por isso a controvérsia ficou registrada como tal (CON-0007) e será confrontada com GBF-040 e GBF-066 no L04.
3. **Experimentação em fases iniciais de apomíticas** (GBF-063): testemunhas por microparcela servem de índice ambiental, combinado com *splines* 2D e a matriz A num modelo misto. Os valores aditivos orientam a escolha de genitores sexuais, e os genotípicos totais a de candidatos apomíticos. O compromisso entre ganho e Ne define quantos indivíduos selecionar.
4. **Domesticação e decisão de investir em espécies nativas** (GBF-010): o contínuo de domesticação de populações e de paisagens orienta a amostragem de germoplasma e o ideótipo. A análise benefício/custo funciona como ferramenta de decisão. O roteiro pode ser transferido a forrageiras nativas como *Paspalum*, *Arachis* e *Stylosanthes*.
5. **Panorama de métodos e regulação** (GBF-064): há uma tipologia completa de métodos, da seleção fenotípica à edição gênica, e uma discussão sobre regulação por processo × por produto. O texto tem conflito de interesse declarado.
6. **Dimensão gerencial dos programas** (GBF-012): objetivos mensuráveis, financiamento de longo prazo e marketing pesam na adoção. Isso reforça a proposta do tema 22.

## 3. Achados críticos (leitura do GBFOR, não afirmações dos autores)

- **GBF-063:** os valores publicados de h² (0,71–0,79) e h²a (0,68–0,73) só são reproduzidos a partir da Tabela 3 quando a variância espacial **é excluída** do denominador, o que contradiz a fórmula impressa. Com a fórmula impressa, para CH, h² ≈ 0,70 e h²a ≈ 0,63. Há ainda notação de σ² inconsistente e uma referência trocada (Fig. 3b em vez de Fig. 2b). A comparação de AIC/BIC entre modelos com efeitos fixos diferentes, sob REML, precisa ser conferida no original.
- **GBF-010:** a razão B/C de 7,2:1 compara o benefício de um único ano com custos acumulados, sem desconto. Serve como exercício e não como avaliação econômica.
- **GBF-014:** os ganhos de 55% e 24,4% são ganhos esperados para um único caráter (MS foliar) e não ganhos realizados. A maior parte dos números é secundária, e é preciso recuperar as fontes primárias antes de citá-los em artigo.
- **GBF-028:** a informação sobre genomas disponíveis está desatualizada (2018).

## 4. Recursos visuais identificados (23 registros: VIS-0001 a VIS-0023)

- **Podem ser reproduzidos com atribuição:** GBF-059 Figs. 1 e 2 (CC BY) e GBF-028 Fig. 1 (Creative Commons; confirmar a versão). As tabelas de GBF-064 só podem ser reproduzidas na íntegra e para uso não comercial, por causa da licença CC BY-NC-ND.
- **Prioridade para redesenho autoral:**
  - VIS-0002, fluxograma das fases de avaliação de apomíticas (GBF-014 Fig. 1);
  - VIS-0003, esquema de hibridação sexual × apomítico (GBF-014 Fig. 2);
  - VIS-0009, delineamento *Within-microsite Checks* (GBF-063 Fig. 1);
  - VIS-0014, ganho × Ne (GBF-063 Fig. 4);
  - VIS-0015, contínuo de domesticação (GBF-010 Tab. 1).
- **Apenas como referência:** todo o GBF-063 (licença exclusiva Springer).
- Nenhuma figura foi recortada para arquivo neste lote. Os recortes de inspeção ficaram fora do repositório.

## 5. Produtos gerados ou atualizados

| Arquivo | Conteúdo |
|---|---|
| `01_fichas/GBF-0{10,12,14,28,59,63,64}.md` | 7 fichas de leitura |
| `02_bancos/recursos_visuais.csv` | 23 registros |
| `02_bancos/metodos_equacoes.csv` | 10 registros (modelo misto espacial, AIC/BIC, h², GS%, Ne, tamanho de amostra, B/C, blocos de cruzamento, modo reprodutivo) |
| `02_bancos/conceitos_evidencias.csv` | 20 registros (2 controvérsias marcadas) |
| `02_bancos/exemplos_casos.csv` | 8 casos (7 de forrageiras) |
| `00_inventario/registro_leitura.csv` | Novo: registro cumulativo de leitura (status, temas revistos, licença) |
| `00_inventario/matriz_bibliografica.csv/.xlsx`, `distribuicao_tematica.csv` | Atualizados a partir do registro |
| `tools/atualizar_matriz.py` (repositório) | Aplica o registro à matriz e recalcula a distribuição temática |

**Revisões temáticas:**
- GBF-063: tema principal passou de 19 para **09**.
- GBF-010: de 05 para **21**.
- GBF-064: de 01 para **17**, e o tema 19 foi retirado.
- GBF-014: os temas 07 e 10 foram acrescentados.
- GBF-059: os temas 17, 15 e 22 foram acrescentados.
- GBF-012: o tema 18 foi acrescentado.
- GBF-028: o tema 16 foi acrescentado.

## 6. Pendências

- Recuperar as fontes primárias citadas como evidência secundária: Savidan 1983; Resende et al. 2002, 2004 e 2014; Euclides et al. 2008; Miles et al. 2006; Jank et al. 2014; Pound 1931. Todas estão marcadas nos bancos.
- Atualizar com a literatura posterior a 2018 sobre genomas de *Urochloa* e *Megathyrsus* e as cultivares lançadas por hibridação, verificando antes de citar.
- Os livros acima de 10 MB (L08) continuam sem via de acesso.
- Opcional: ler a lista de referências de GBF-063 e GBF-064 para alimentar as `referencias_recomendadas.csv`.

## 7. Próxima unidade de trabalho

**L02, História e fundamentos (8 documentos, ≈122 p.):**
- GBF-015, Hallauer 2011;
- GBF-023, Lee et al. 2015;
- GBF-067, Ramalho et al. 2025;
- GBF-055, Sussmilch et al. 2022;
- GBF-009, Allard 1999;
- GBF-045, Ramalho & Marques 2021;
- GBF-019, Breseghello & Coelho 2013;
- GBF-050, Yan 2021.

Comando: **"Continue"** (ou "Continuar L02").
