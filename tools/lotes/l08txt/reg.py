import csv
p='/mnt/project-files/gbfor/00_inventario/registro_leitura.csv'
with open(p,encoding='utf-8-sig') as f: hdr=next(csv.reader(f,delimiter=';'))
print(hdr)
D='2026-12-07'; St='Lido integralmente (texto .txt enviado pelo usuário)'
rows=[
['GBF-004','L08-txt',D,St,'03;01;05;06;19','CLA;SEM;HIS;DID','© ASA/CSSA','Harlan, J.R.','Crops and Man, 2nd ed. ASA/CSSA, Madison (1992)','não localizado','pp. 1–243 (referências não vieram no .txt); caps. 5–7 por extenso; pools gênicos e domesticação de gramíneas nativas'],
['GBF-002','L08-txt',D,St,'03;05;01;06;19','CLA;HIS;EST','© Mouton','Harlan, J.R.; de Wet, J.M.J.; Stemler, A.B.L. (eds.)','Origins of African Plant Domestication. Mouton, The Hague (1976)','não se aplica','17 capítulos; Portères, de Wet et al. e Harlan & Stemler por extenso; Brachiaria deflexa, sorgo, Johnson grass'],
['GBF-006','L08-txt',D,St,'07;01;06;04;08;10;19;20','CLA;DID;HIS','© Taylor & Francis','Stoskopf, N.C.; Tomes, D.T.; Christie, B.R.','Plant Breeding: Theory and Practice. Westview Press (1993); reimpr. Routledge 2019','não localizado','Edição 1993 conferida (arquivo diz 1994); caps. 15, 16 (perenes) e 20 (apomixia) por extenso; erros no ex. de h² realizada e na Fig. 20.6'],
['GBF-007','L08-txt',D,St,'07;19;01;02;04;06;10;20','CLA;DID','© Iowa State Univ. Press','Poehlman, J.M.; Sleper, D.A.','Breeding Field Crops, 4th ed. Iowa State University Press (1995)','não se aplica','4ª ed. 1995 conferida (arquivo diz 1999; ano não aparece no texto); caps. 1–4 e 20 (forrageiras) por extenso'],
['GBF-022','L08-txt',D,'Lido integralmente (texto .txt enviado pelo usuário; caps. 3–21 por resumo, conclusão e busca dirigida)','05;03;21;19;07;14;17;06','REV;FOR;CAS','© Springer 2015','Al-Khayri, J.M.; Jain, S.M.; Johnson, D.V. (eds.)','Advances in Plant Breeding Strategies: Breeding, Biotechnology and Molecular Tools, vol. 1. Springer, Cham (2015)','10.1007/978-3-319-22521-0','21 capítulos; Acquaah (apomixia, sintéticas) por extenso; divergência com GBF-006 sobre Syn 2 em autotetraploides'],
]
with open(p,'a',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter=';')
    for r in rows: assert len(r)==len(hdr); w.writerow(r)
print('ok')
