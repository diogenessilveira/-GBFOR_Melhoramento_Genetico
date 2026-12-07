# GBFOR — Relatório do Lote L09: leituras rápidas (editoriais, comentários, cartas e artigos curtos)

Data: 2026-12-07.

## 1. Documentos examinados (10; total acumulado: 64 de 69)

| ID | Documento | Tipo |
|---|---|---|
| GBF-033 | Bernardo (2020), *Crop Sci.*: software RRBLUP, GModel e SNP-QC | Carta |
| GBF-069 | Sarun (2026), *J. Agric. Environ.* 3(3):460–465 | Síntese curta |
| GBF-052 | Ciampitti, Briat, Gastal & Lemaire (2022), *Commun. Biol.* 5:823: NUE × NNI | Comentário |
| GBF-062 | Khaipho-Burch et al. (2023), *Nature* 621:470–473: validação de genes para produtividade | Comentário |
| GBF-017 | DoVale et al. (2012), *PAB* 47:385–392: efeitos gênicos de EUN em milho | Artigo |
| GBF-057 | Alvino et al. (2023), *Rev. FCA UNCuyo* 55:126–139: trilha em feijão-caupi | Artigo |
| GBF-037 | Nawaz & Chung (2020), *Genes* 11:1255 | Editorial |
| GBF-060 | Cortés & Du (2023), *IJMS* 24:9977 | Editorial |
| GBF-061 | Cortés, Castillejo & Yockteng (2023), *Agronomy* 13:1401 | Editorial |
| GBF-027 | Shelton & Tracy (2017), *Crop Sci.* 57:1823–1835: melhoramento público nos EUA | Levantamento |

**Os 5 livros do L08 (GBF-002, 004, 006, 007, 022) ficam adiados por decisão do usuário** (2026-12-07). Com isso, **a Etapa 02 está concluída para os 64 documentos acessíveis.**

## 2. Principais conhecimentos recuperados
- **Eficiência no uso de N.** A NUE tradicional mede responsividade ao fertilizante, não uma propriedade do genótipo. O NNI e a curva crítica de diluição (Nup = aW^b) são as covariáveis propostas para separar demanda e suprimento (GBF-052; MET-0081, MET-0082). Isso tem **relevância direta para forrageiras**: a curva crítica foi validada em *Festuca*.
- **Validação de genes para produtividade.** Ganhos validados são de 1–5% por geração. No programa da Corteva, 22 de 1.671 genes passaram do primeiro ensaio e só *zmm28* deu cerca de +2%. O comentário propõe cinco critérios mínimos de ensaio (GBF-062; MET-0085), que servem como lista de verificação para leitura crítica e VCU.
- **Melhoramento público como correção de falha de mercado (GBF-027).**
  - 55% dos melhoristas públicos dos EUA têm 21 anos ou mais de carreira;
  - 67,7% relatam restrição por MTAs;
  - os royalties são cerca de 12% do orçamento;
  - é um paralelo direto com as forrageiras tropicais no Brasil (inferência do GBFOR).
- **Tipologias úteis para aula:** a abordagem molecular, do germoplasma à introgressão (GBF-060, Tabela 1), e as camadas ômicas até a envirômica (GBF-061, Figura 1).

## 3. Achados críticos (leitura do GBFOR)
- **GBF-017:** em dose fixa de N, EUN = MPS/Naplicado, portanto **EUN ≡ MPS × constante**. Verificado: h², σ²d/σ²a, CV e LRT idênticos, e rg = 1,00. A "seleção indireta pela MPS" é tautológica. A "interação simples" contradiz a análise conjunta (híbridos não significativos e interação altamente significativa). A fórmula de Spearman está mal grafada. **GBF-052 fornece a crítica conceitual do mesmo problema.**
- **GBF-057:**
  - a trilha genotípica tem 12 variáveis para 8 genótipos e é indefinida;
  - os efeitos de FL e DAFFH são exatamente simétricos, o que implica r = −1;
  - PP = GY + SS;
  - VG, H² e CVg foram conferidos.
- **GBF-027:** probabilidades condicionais invertidas no texto (64,0% e 47,9% são P(orçamento | percepção), não o inverso). Royalties aparecem como 12,8% no texto e 12,3% na Tabela 7. Os log-odds foram conferidos.
- **GBF-052:** volumes implausíveis em três referências e uma seção "*Code availability*" num comentário sem análise.
- **GBF-037:** a meta de Ray et al. (2013) de 2,4% de ganho **ao ano** aparece sem "ao ano".
- **GBF-060:** introgressão "sorgo → arroz" é afirmação extraordinária; verificar a fonte primária.
- **GBF-069:** citação interna inconsistente, referência duplicada e baixo valor como fonte.

## 4. Recursos visuais (15 registros: VIS-0193 a VIS-0207)
- **Reproduzíveis com atribuição (CC BY):**
  - GBF-052, Figuras 1–2 (curva de resposta a N; NNI e alometria), **prioritárias para aula**;
  - GBF-061, Figura 1 (camadas ômicas);
  - GBF-060, Tabela 1;
  - GBF-037, Figuras 1–2 (licença a confirmar).
- **Reproduzir sem modificação (CC BY-NC-ND):** GBF-027, Tabelas 3 e 6 e Figura 3.
- **Referência para versão autoral:** GBF-017, Tabelas 1 e 3 e Figura 1; GBF-057, Figura 1 e Tabela 3; quadro de GBF-062.

## 5. Produtos gerados ou atualizados
- **10 fichas novas** em `01_fichas/`.
- **Bancos:**

| Banco | Registros novos | Total |
|---|---|---|
| Recursos visuais | VIS-0193–0207 (+15) | 207 |
| Métodos e equações | MET-0081–0085 (+5) | 85 |
| Conceitos e evidências | CON-0132–0143 (+12) | 143 |
| Exemplos e casos | CAS-0063–0067 (+5) | 67 |
| Referências recomendadas | +7 (Moll et al. 1982; Lemaire et al. 2008; Ray et al. 2013; Simmons et al. 2021; Frey 1996; Crossa et al. 2021; Campuzano-Duque et al. 2022) | 87 |

- **Registro de leitura:** +10 linhas (64 documentos lidos). `matriz_bibliografica.csv` atualizada.

## 6. Pendências
- **DOIs a conferir:** GBF-017, GBF-057, GBF-062.
- **Licenças a confirmar:** GBF-017 (PAB), GBF-057, GBF-037 e GBF-061 (MDPI).
- **Título a conferir:** Simmons et al. (2021).
- **Link do software** de GBF-033.
- **L08 (5 livros) adiado.** Pode ser retomado quando houver PDFs divididos por capítulo (menos de 10 MB) ou acesso a uma pasta local.
- **Pendências anteriores** (L03–L07) seguem nos relatórios respectivos.

## 7. Próxima unidade de trabalho
**Etapas 03–04, consolidação da base** (sem novas leituras):
1. revisão de duplicidades e de consistência entre os bancos (IDs, temas, licenças, referências repetidas);
2. índice temático navegável (temas 01–20 → fichas, CON, MET, VIS, CAS);
3. visões de aplicação em aulas e palestras e em artigos (produtos 8 e 9), geradas a partir das colunas de uso dos bancos;
4. lista consolidada de lacunas do acervo e de referências complementares prioritárias, com ênfase em forrageiras.
