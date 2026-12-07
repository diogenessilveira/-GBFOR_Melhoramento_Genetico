import csv
p='/mnt/project-files/gbfor/00_inventario/registro_leitura.csv'
hdr=next(csv.reader(open(p,encoding='utf-8-sig'),delimiter=';'))
L='Lido integralmente'; D='2026-12-07'
R=[
['GBF-020','L07',D,L,'08;10;11;09;12','EXP;DID;CAS','© 2013 autor, todos os direitos reservados','Nardino, M. (orient. Souza, V.Q.)','Dissertação (Mestrado), UFSM Frederico Westphalen, 94 p. (2013)','Sem DOI','Caps. II e III integrais; Tab. 1 contradiz interação alegada; F contra resíduo; % SQ inflada por gl; IC de Knapp de 90% com gl 120/240; trilha com det(R)=4,05 e soma de DC ≈ −0,002 × r 0,325'],
['GBF-024','L07',D,L,'13;12;10;04;05;07;09','EXP;DID;CAS','Tese UFPel; sem licença declarada','Nardino, M. (orient. Maia, L.C.)','Tese (Doutorado), PPG Agronomia UFPel, 103 f. (2015)','Sem DOI','Tab. 3.3 (REML) toda conferida (L=8, r=3); resumo diz 5 ambientes; h² dentro de S1 implausível; Tab. 4.6 com QMG(RG) < QME e rG reportada; n=324 no teste t; Fig. 5.3 soma 90,33%; anos inconsistentes'],
['GBF-005','L07',D,L,'04;06;02;08;07','EXP;CLA;DID;CAS','Dissertação ESALQ/USP; sem licença declarada','Pulcinelli, C.E. (orient. Geraldi, I.O.)','Dissertação (Mestrado), ESALQ/USP, Piracicaba, 67 p. (1992)','Sem DOI','PDF digitalizado (OCR); Tab. 5 reproduzida só com codificação materna; Tab. 13/15 reproduzidas por OLS (m de C ≈ 11,19, não 11,9112); PA/PB trocados entre resumo e métodos; gl de resíduo trocados nas Tab. 9–12'],
]
with open(p,'a',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter=';')
    for r in R: assert len(r)==len(hdr); w.writerow(r)
rows=list(csv.reader(open(p,encoding='utf-8-sig'),delimiter=';'))
print(len(rows)-1, len({r[0] for r in rows[1:] if r[3]==L}))
