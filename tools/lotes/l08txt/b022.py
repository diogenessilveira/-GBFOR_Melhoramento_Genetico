import sys; sys.path.insert(0,'/home/user/l08t'); from app import app
S='GBF-022'; N='Leitura integral (.txt do usuário, L08-txt)'
app('CON',[
['CON-0197','controversia','Sintéticas de autotetraploides (alfafa) sofreriam declínio significativo de vigor na Syn 2 (Acquaah, citando Briggs & Knowles 1967), em contraste com Tysdal (1948, via GBF-006), para quem a Syn 2 mantém o rendimento dentro de margem estreita','interpretacao','Medicago sativa',S,'145','08;07;19;06','PG','discussao','Comparar com GBF-006 p. 312 e MET-0088'],
['CON-0198','conceito','Seis tipos de cultivar conforme o sistema reprodutivo: linha pura, polinização aberta, híbrido, clonal, apomítico e multilinha; apomixia é comum em gramíneas forrageiras perenes','interpretacao','Plantas cultivadas',S,'115; 134','07;06;19','G','contextualizacao',N],
['CON-0199','evidencia','Duplo-haploides: até 30% da área de trigo de primavera do Canadá com cultivares DH; com seleção por marcadores a atrição é alta (≈1 planta em 1.000 após 10 locos, 50% de perda por loco)','interpretacao','Triticum aestivum; cereais',S,'241; 272','07;14','PG','metodo','Conferido: 1000 × 0,5^10 ≈ 1'],
['CON-0200','evidencia','Intragênese em forrageiras: alfafa com silenciamento de Comt (menos lignina) e azevém-perene com Lpvp1 (tolerância à seca)','experimental','Medicago sativa; Lolium perenne',S,'355–357 (Tab. 12.3)','17;19','PG','contextualizacao',N],
['CON-0201','conceito','Melhoramento assistido por marcadores (MAS, MABC, MAGP, MARS, seleção genômica) complementa, mas não substitui, o melhoramento convencional','interpretacao','Plantas cultivadas',S,'431; 465','14;15','G;PG','contextualizacao','Jiang'],
])
app('VIS',[
['VIS-0239',S,'Tabela','15.1','436','Comparação de RFLP, RAPD, AFLP, SSR e SNP (abundância, cobertura, herança, custo etc.)','marcadores moleculares','14','G;PG','adaptar','© Springer 2015','Atualizar com GBS/arrays','—'],
['VIS-0240',S,'Figura','5.12','148','Passos gerais para melhorar espécies apomíticas com floração (P1 × P2 → F1 → plantas espaçadas → ensaios)','apomixia; métodos de melhoramento','06;07;19','G','referencia_para_autoral','© Springer 2015','Redesenhar com etapa de identificação de sexuais','—'],
['VIS-0241',S,'Tabela','12.3','357','Aplicações de intragênese em forrageiras perenes (azevém, alfafa)','cisgenia; intragenia; forrageiras','17;19','PG','adaptar','© Springer 2015','—','—'],
])
