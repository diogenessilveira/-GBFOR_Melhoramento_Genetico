# Relatório — Consolidação da base (Etapas 03–04)

Data: 2026-12-07. Nesta unidade não houve leitura de novos documentos do acervo. O trabalho foi revisar os bancos e gerar os produtos 4–10 a partir deles.

## 1. Revisão de consistência

| Verificação | Resultado |
|---|---|
| IDs duplicados, lacunas de numeração e comprimento de linha em CON, MET, VIS e CAS | Nenhum problema |
| `Fonte_ID` sem obra correspondente na matriz | Nenhum |
| Temas 21 e 22 | Já estavam definidos como propostos no README e na Etapa 01. Foram mantidos. |
| Referências complementares duplicadas | Falconer 1996, Hallauer 2010, Finlay & Wilkinson 1963, Meuwissen 2001 (3 linhas) e Cobb 2019. As 87 linhas viraram 81: os temas foram unidos e as justificativas preservadas. Meuwissen 2001 foi conferido e não está no acervo. |
| Vocabulário de nível (`P`, `D`) | Normalizado para `palestra` e `divulgacao` |
| Códigos de uso dos recursos visuais (6 variantes) | Reduzidos a 4. Dos 24 recursos `reproduzir`, 20 viraram RP e 4, por terem licença CC BY-NC-ND, viraram RND. Os 3 `reproduzir_sem_modificacao` também viraram RND. Onde a licença não estava confirmada, a nota "a confirmar" foi mantida ou acrescentada. |
| Itens quase duplicados (similaridade textual > 0,72) | CAS-0009 × CAS-0011 e CAS-0017 × CAS-0025 têm o mesmo tema, mas espécies e fontes diferentes. Foram mantidos. |

O registro linha a linha está em `tools/lotes/consolidacao_normalizacao.log`, e os scripts em `tools/lotes/consolidacao_*.py`.

## 2. Produtos gerados (`03_produtos/`)

1. **Índice temático** (`indice_tematico.md`), produtos 3 a 7 navegáveis por tema. Tem uma tabela de cobertura e, para cada tema 01–22, as obras com marcação de tema principal e de status de leitura, além dos CON, MET, VIS e CAS com fonte e página.
2. **Aplicação em aulas e palestras** (`aplicacao_aulas_palestras.md`), produto 8. Organiza tema → leituras-base → G, PG e palestra, e indica o código de uso de cada visual (RP, RND, RA, AD).
3. **Aplicação em artigos** (`aplicacao_artigos.md`), produto 9. Organiza seção do manuscrito → tema, com a natureza de cada evidência e a lista das 13 controvérsias.
4. **Recorte forrageiras** (`recorte_forrageiras.md`): 10 obras, 23 CON, 5 MET, 15 VIS e 11 CAS.
5. **Referências por tema** (`referencias_por_tema.md`), produto 10, e **cobertura** (`cobertura_tematica.csv`).
6. **Lacunas e prioridades** (`lacunas_e_prioridades.md`), redigido à mão: 9 lacunas ordenadas, convergências entre métodos e 9 referências novas para forrageiras.

Os itens 1 a 5 são regeneráveis com `python3 -I tools/gerar_visoes.py gbfor/`.

## 3. Principais achados da consolidação

- O núcleo mais estratégico para o GBFOR (06, apomixia e poliploidia) é o mais frágil da base. Só 1 obra o tem como tema principal, e não há caso forrageiro.
- A seleção genômica é o tema com mais obras (28), mas nenhum caso vem de forrageiras.
- Leguminosas forrageiras, modelos para cortes repetidos, fenotipagem de biomassa e avaliação animal são lacunas.
- Os temas 05, 07, 09, 10, 12 e 20 já sustentam aulas completas. Cada um tem pelo menos 25 recursos visuais e pelo menos 7 casos.

## 4. Referências acrescentadas

As 9 referências novas cobrem apomixia, genômica de *Urochloa* e seleção genômica em alfafa: Conner 2015, Worthington 2016 e 2019, Ferreira 2021, Tomaszewska 2023, Moraes 2023, Simeão 2026, Nazzicari 2024 e Medina 2020. Os metadados e DOIs foram conferidos no PubMed. Nenhuma foi lida, e todas estão marcadas assim no banco.

## 5. Pendências

- Livros do L08 (GBF-002, 004, 006, 007 e 022): aguardam acesso.
- Lacunas sem referência verificada: medidas repetidas e permanência em perenes, fenotipagem de biomassa forrageira, avaliação animal, índices em forrageiras e espécies nativas.
- DOIs e licenças "a confirmar" herdados dos relatórios L03–L09.

## 6. Próxima unidade de trabalho

Etapa 05, uso da base. Há duas frentes possíveis, em ordem sugerida:

- **(a)** Lote L10 de leitura com as referências novas de acesso aberto (Ferreira 2021, Tomaszewska 2023, Worthington 2016 e 2019, Nazzicari 2024 e Conner 2015, todas em PMC ou de acesso aberto, a confirmar). O objetivo é fechar a lacuna 06 com fontes primárias.
- **(b)** Primeiro produto acadêmico a partir da base, como uma aula, uma palestra ou a fundamentação de um artigo, conforme a demanda do usuário.
