# GBFOR — Relatório do Lote L07: teses e dissertações (biometria aplicada)

Data: 2026-12-07.

## 1. Documentos examinados (3; total acumulado: 54 de 69)

| ID | Documento | Leitura |
|---|---|---|
| GBF-020 | Nardino (2013), dissertação UFSM: dialelo parcial 15 × 8 em milho, 5 ambientes, correlações e trilha | Caps. II e III integrais (Tabelas 1–14); revisão por varredura |
| GBF-024 | Nardino (2015), tese UFPel: famílias S1 de crioulos, REML/BLUP/MHPRVG em VCU, correlações rP/rG/rE, soma térmica | Métodos, todas as tabelas e conclusões dos 4 estudos; Fig. 5.3 conferida em imagem |
| GBF-005 | Pulcinelli (1992), dissertação ESALQ: herança do teor de proteína e da produção em soja (recíprocos e médias de gerações) | Métodos, resultados (Tabelas 2–16) e conclusões; PDF digitalizado com OCR |

As três têm valor sobretudo **didático e metodológico**. Os números centrais foram recalculados pelo GBFOR.

## 2. Principais conhecimentos recuperados
- **Modelos mistos em VCU (GBF-024, cap. II).** É o exemplo mais limpo do acervo até aqui: σ²g = 0,376, σ²ge = 0,167, σ²e = 1,037, h²mg = 0,854, Ac = 0,924, r_gloc = 0,692. Todos os valores foram reproduzidos com L = 8 e r = 3, e o caso está pronto para aula de REML/BLUP e MHPRVG (MET-0075, MET-0076; CAS-0058).
- **Caracteres de semente e geração da planta-mãe (GBF-005).** Os F1 recíprocos seguem a mãe (36,2% contra 30,1% de proteína), e os contrastes citoplasmáticos são desprezíveis. A Tabela 5 só é reproduzida quando cada geração é codificada pelo genótipo da planta que produziu a semente. É uma lição metodológica explícita (MET-0080; CON-0128).
- **Médias de gerações (GBF-005).** Teor de proteína com controle aditivo (d = 1,40; h e desvios não significativos; R² = 0,99). Produção com dominância e desvios significativos (epistasia). As Tabelas 13–16 foram reproduzidas por mínimos quadrados (MET-0079; CAS-0062).
- **Dialelo parcial entre grupos heteróticos (GBF-020).** Linhagens 15 e 4 (grupo I) e 3′ e 4′ (grupo II) têm CGC favorável para rendimento. A restrição Σⱼ sᵢⱼ = 0 foi verificada nas linhas da Tabela 9 (CAS-0056).
- **Morfologia do pendão.** A distância do último nó à 1ª ramificação (DUN) foi o caráter de pendão mais associado, negativamente, ao rendimento (rG = −0,68). Tratar como hipótese, por causa das inconsistências da trilha (CON-0131).

## 3. Achados críticos (leitura do GBFOR; não são afirmações dos autores)

Este lote rendeu o maior conjunto de **erros de biometria verificáveis** do acervo. Eles foram convertidos em conceitos de ensino (CON-0118 a CON-0127):

- **GBF-020:**
  - A Tabela 1 tem todos os QM de cruzamentos × ambientes não significativos, mas o texto afirma interação significativa.
  - Os testes F parecem ter usado o resíduo como denominador.
  - O "predomínio não aditivo" se baseia em % de SQ inflada pelos gl; os QM indicam o contrário.
  - O IC de Knapp é, na verdade, de 90% e usa gl 120/240.
  - Na trilha, o determinante informado é 4,05 (impossível para uma matriz de correlação), e a soma dos efeitos de DC dá ≈ −0,002 contra r = 0,325.
  - Foi usada crista com colinearidade fraca, e a linguagem é causal.
- **GBF-024:**
  - O resumo fala em 5 ambientes, e o capítulo usa 8. Os anos dos estudos são contraditórios.
  - As h² dentro de famílias S1, de 0,74 a 1,00, são implausíveis (hipótese: testemunhas F1 subestimam σ²E).
  - Na Tabela 4.6, QMG(RG) < QME, mas há rG de RG reportadas e híbrido marcado como significativo.
  - O teste t das correlações usa n = 324 parcelas (pseudorreplicação).
  - No cap. IV, as inferências de ação gênica não têm suporte no delineamento, e as frequências da Fig. 5.3 somam 90,33%.
- **GBF-005:**
  - A identidade de PA e PB está trocada entre o resumo e os métodos.
  - Na Tabela 13, m = 11,9112 deveria ser ≈ 11,19.
  - Os gl de resíduo estão trocados nas Tabelas 9–12.
  - A heterose de 58–84% é extrapolada de gerações avançadas sob um modelo com desvios significativos.
  - A etapa 1 não tem repetição.

## 4. Recursos visuais identificados (19 registros: VIS-0174 a VIS-0192)
Todos são **referência para versão autoral**: teses e dissertações sem licença aberta declarada.

**Maior valor didático:**
- GBF-005, Figura 2 (efeitos paterno, materno e citoplasmático) e Tabela 2 (coeficientes de médias de gerações);
- GBF-024, Tabela 3.3 (parâmetros REML recalculáveis).

**Exercícios de leitura crítica:**
- GBF-020, Tabelas 1 e 12–14;
- GBF-024, Tabelas 2.2 e 4.6–4.7.

## 5. Produtos gerados ou atualizados
- **3 fichas novas:** `01_fichas/GBF-020.md`, `GBF-024.md`, `GBF-005.md`.
- **Bancos:**

| Banco | Registros novos | Total |
|---|---|---|
| Recursos visuais | VIS-0174–0192 (+19) | 192 |
| Métodos e equações | MET-0071–0080 (+10) | 80 |
| Conceitos e evidências | CON-0118–0131 (+14) | 131 |
| Exemplos e casos | CAS-0056–0062 (+7) | 62 |
| Referências recomendadas | +7 (Knapp et al. 1985; Wright 1921; Mode & Robinson 1959; Carvalho & Cruz 1996; Mather & Jinks 1984; Singh & Hadley 1972; Brim & Burton 1979) | 80 |

- **Métodos novos:** dialelo parcial; IC de Knapp; trilha e trilha em crista; componentes entre e dentro com testemunhas intercalares; parâmetros REML de ensaios multiambientes; MHVG/PRVG/MHPRVG; rP/rG/rE por produtos médios; graus-dia; médias de gerações; recíprocos de Singh & Hadley.
- **Registro de leitura:** +3 linhas (54 documentos lidos). `matriz_bibliografica.csv` atualizada.

## 6. Pendências
- **Publicações derivadas:** verificar se os capítulos de GBF-020 e GBF-024 foram publicados em periódicos. Se foram, citar a versão publicada.
- **Grafia de referência:** em Knapp et al. (1985), as listas trazem "Ross, M.W."; conferir no original. A forma exata das equações do IC também deve ser conferida no original.
- **Pendências anteriores** (L03–L06) seguem como listadas nos relatórios respectivos.
- **L08 (livros GBF-002, 004, 006, 007, 022) continua bloqueado.** Os arquivos têm de 11 a 31 MB e excedem o limite de download do conector do Google Drive (cerca de 10 MB). **Depende do usuário**, por uma destas vias:
  - (a) colocar no Drive versões divididas por capítulo, com menos de 10 MB cada;
  - (b) indicar os capítulos prioritários para extração;
  - (c) conectar uma pasta local do computador que contenha os PDFs.
- **Lacunas do acervo para forrageiras:**
  - dialelos e médias de gerações em gramíneas apomíticas e leguminosas forrageiras;
  - REML/BLUP com medidas repetidas (cortes) em VCU de forrageiras.

## 7. Próxima unidade de trabalho
**L09, leitura rápida** de GBF-037, 060, 061, 062, 052, 027, 017, 057, 033 e 069 (editoriais, comentários e textos curtos). Não depende de acesso. Depois vem o L08, quando os livros estiverem acessíveis.
