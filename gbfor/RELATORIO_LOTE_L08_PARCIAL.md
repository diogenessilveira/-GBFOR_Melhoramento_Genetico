# Relatório — Lote L08 (parcial): os cinco livros acima de 10 MB

Data: 2026-12-07. O pedido do usuário foi "Faça a leitura de tudo dentro da pasta".

## 1. Verificação da pasta
- A busca recursiva na pasta do Drive e nas subpastas encontrou **71 arquivos** (69 PDFs e 2 DOCX). **Todos já estavam inventariados**, e não há arquivos novos.
- Aono 2022 e Martins 2023 **não estão na pasta**. Constam apenas em `referencias_recomendadas.csv` como referências complementares.
- Os 64 documentos acessíveis já tinham sido lidos integralmente (L01–L09). Faltavam os cinco livros acima de 10 MB.

## 2. Nova tentativa de acesso aos livros
| Via | Resultado |
|---|---|
| `download_file_content` (PDF inteiro) | Continua bloqueado. O conector recusa arquivos acima de 10 MB ("trying again won't help"). |
| Link público | Os arquivos são privados (visibility = PRIVATE), então não há download direto. |
| `read_file_content` (texto) | **Funcionou parcialmente.** O conector devolve só o **início** de cada livro, entre 145 mil e 225 mil caracteres, o que dá cerca de 56–69 páginas impressas. As figuras não vêm, só as legendas. |

## 3. O que foi lido
| ID | Obra | Trecho lido | Ficha |
|---|---|---|---|
| GBF-007 | Poehlman & Sleper 1995, *Breeding Field Crops* 4ª ed. | pp. 1–66: caps. 1–4 (história, reprodução e apomixia, recombinação, herança quantitativa) | [GBF-007](01_fichas/GBF-007.md) |
| GBF-006 | Stoskopf, Tomes & Christie 1993, *Plant Breeding: Theory and Practice* | pp. 1–56: caps. 1–2 e início do 3 (história até 1900, sistemas reprodutivos, apomixia, meiose) | [GBF-006](01_fichas/GBF-006.md) |
| GBF-004 | Harlan 1992, *Crops and Man* 2ª ed. | pp. 1–66: caps. 1–2 e início do 3 (coletores, modelos de origem, Vavilov, ecologia, definição de cultura) | [GBF-004](01_fichas/GBF-004.md) |
| GBF-002 | Harlan, de Wet & Stemler (eds.) 1976, *Origins of African Plant Domestication* | pp. 1–61: introdução e seções 1–2 | [GBF-002](01_fichas/GBF-002.md) |
| GBF-022 | Al-Khayri et al. (eds.) 2015, *Advances in Plant Breeding Strategies* vol. 1 | pp. 1–69: caps. 1 (Pampa), 2 (melhoramento descentralizado e participativo) e início do 3 | [GBF-022](01_fichas/GBF-022.md) |

**Método e limites:**
- Os trechos centrais foram lidos na íntegra: apomixia, herança quantitativa, tendências de domesticação, *Bromus auleticus* e os resultados do cap. 2.
- Os trechos narrativos longos foram lidos sobre **texto condensado por parágrafo**.
- As páginas citadas foram conferidas pelos cabeçalhos de página do texto extraído.
- As fichas trazem o rótulo **FICHA PARCIAL** e listam os capítulos não lidos.

## 4. Principais conhecimentos recuperados
1. **Síndrome de domesticação, texto-fonte** (GBF-002, pp. 6–8): perda da abscisão, maturação uniforme, sementes maiores por competição de plântulas, perda de dormência, multiplicação e condensação da inflorescência.
2. ***Brachiaria deflexa*** tem raça domesticada para grão no Futa Djalon (GBF-002, p. 10). É um caso raro no gênero das braquiárias.
3. ***Bromus auleticus***, forrageira nativa do Pampa, está em domesticação incipiente, com gargalos em semente e estabelecimento (GBF-022, p. 13). O pastejo aparece como domesticação da paisagem (pp. 13–14).
4. **Apomixia:**
   - Poehlman (GBF-007, pp. 35–37) traz uma hierarquia correta dos tipos e a Tabela 2.2 de doadores;
   - Stoskopf (GBF-006, p. 44) **define a aposporia de forma incorreta**: o que descreve é embrionia adventícia;
   - Stoskopf registra o caso de buffelgrass, com três híbridos apomíticos lançados como cultivares.
5. **Harlan:**
   - domesticação ≠ cultivo;
   - gradiente silvestre-tolerado-encorajado-domesticado;
   - centros × não-centros e crítica a Vavilov;
   - a pergunta passa a ser "por que cultivar?" (GBF-004).
6. **Melhoramento descentralizado e participativo** para espécies negligenciadas (GBF-022, cap. 2): delineamento mãe-e-bebê e ganhos de quinoa e amaranto. Esses ganhos têm base fraca, porque são medidos contra o próprio composto.
7. **Verificação numérica:** a Tabela 4.3 de Poehlman (média 11; s² = 1,27; CV = 10,3%) foi refeita e confere.

## 5. Bancos atualizados
| Banco | Novos itens |
|---|---|
| Conceitos e evidências | CON-0144 a CON-0157 (14) |
| Métodos e equações | MET-0086 e MET-0087 (2) |
| Recursos visuais | VIS-0208 a VIS-0215 (8), conteúdo pela legenda, todos RA |
| Casos | CAS-0068 a CAS-0071 (4), dos quais 2 de forrageiras |
| Registro de leitura | 5 linhas com status "Lido parcialmente" |

A matriz e as visões em `03_produtos/` foram regeneradas. O índice agora marca leitura parcial com ◐.

## 6. Pendências e o que o usuário precisa fazer
Os capítulos mais valiosos desses livros para o GBFOR **ficaram fora do trecho acessível**:
- Poehlman, cap. 20, sobre forrageiras alógamas;
- Stoskopf, cap. 20, sobre apomixia;
- Harlan 1992, cap. 5, sobre pools gênicos;
- Harlan 1976, capítulos sobre culturas africanas;
- Al-Khayri, caps. 5 em diante.

Há duas formas de liberar o restante:
- **(a)** Dividir cada PDF em partes **menores que 10 MB** (por capítulo ou blocos de cerca de 50 páginas) e salvá-las na mesma pasta do Drive. Qualquer ferramenta de PDF serve.
- **(b)** Conectar o computador onde os PDFs estão salvos, por exemplo pela pasta sincronizada do Google Drive. Assim os arquivos completos são lidos sem limite de 10 MB.

## 7. Próxima unidade
- Com acesso liberado: completar a leitura dos cinco livros, a começar pelos capítulos prioritários listados acima.
- Sem acesso: lote L10 com as referências de acesso aberto para a lacuna de apomixia (ver `03_produtos/lacunas_e_prioridades.md`).
