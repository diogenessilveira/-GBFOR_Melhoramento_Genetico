import csv
P='/mnt/project-files/gbfor/00_inventario/registro_leitura.csv'
h=next(csv.reader(open(P,encoding='utf-8-sig'),delimiter=';'))
D='2026-12-07'
rows=[
['GBF-007','L08-parcial',D,'Lido parcialmente (pp. 1–66 de 494; caps. 1–4)','07;01;02;04;06;19','CLA;DID','© Iowa State Univ. Press','Poehlman, J.M.; Sleper, D.A.','Breeding Field Crops, 4th ed. Iowa State University Press (1995)','não se aplica','Texto via read_file_content (PDF 13,8 MB); cap. 20 (forrageiras) não lido; Tabela 4.3 conferida'],
['GBF-006','L08-parcial',D,'Lido parcialmente (pp. 1–56; caps. 1–2 e início do 3)','01;06;02;07','CLA;DID;HIS','© Taylor & Francis','Stoskopf, N.C.; Tomes, D.T.; Christie, B.R.','Plant Breeding: Theory and Practice. Westview Press (1993); reimpr. Routledge 2019','não localizado','Texto via read_file_content (PDF 25,2 MB); definição de aposporia incorreta (p. 44); cap. 20 (apomixia) não lido'],
['GBF-004','L08-parcial',D,'Lido parcialmente (pp. 1–66; caps. 1–2 e início do 3)','03;01;05','CLA;SEM;HIS','© ASA/CSSA','Harlan, J.R.','Crops and Man, 2nd ed. ASA/CSSA, Madison (1992)','não localizado','Texto via read_file_content (PDF 15,9 MB); cap. 5 (pools gênicos) não lido'],
['GBF-002','L08-parcial',D,'Lido parcialmente (pp. 1–61; introdução e seções 1–2)','03;05;01;19','CLA;HIS','© Mouton','Harlan, J.R.; de Wet, J.M.J.; Stemler, A.B.L. (eds.)','Origins of African Plant Domestication. Mouton, The Hague/Paris (1976)','não se aplica','Texto via read_file_content (PDF 31,5 MB); capítulos de culturas não lidos'],
['GBF-022','L08-parcial',D,'Lido parcialmente (pp. 1–69; caps. 1–2 e início do 3)','05;03;21;19;07','REV;FOR;CAS','© Springer 2015','Al-Khayri, J.M.; Jain, S.M.; Johnson, D.V. (eds.)','Advances in Plant Breeding Strategies: Breeding, Biotechnology and Molecular Tools, vol. 1. Springer, Cham (2015)','documento','DOI 10.1007/978-3-319-22521-0; texto via read_file_content (PDF 11,2 MB)'],
]
with open(P,'a',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter=';')
    for r in rows: assert len(r)==len(h); w.writerow(r)
print(len(rows))
