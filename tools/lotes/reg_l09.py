import csv
p='/mnt/project-files/gbfor/00_inventario/registro_leitura.csv'
hdr=next(csv.reader(open(p,encoding='utf-8-sig'),delimiter=';'))
L='Lido integralmente'; D='2026-12-07'
R=[
['GBF-033','L09',D,L,'15;14;13','DID','© 2020 os autores; Crop Science © CSSA','Bernardo, R.','Crop Science (Letter to the Editor), 2020, p.1','10.1002/csc2.20013','Carta de 1 p.; programas RRBLUP/GModel/SNP-QC em Fortran para Windows; link não verificado em 2026'],
['GBF-069','L09',D,L,'01;07;15','REV','© Journal of Agriculture and Environment 2026','Sarun, H.','Journal of Agriculture and Environment 3(3): 460-465 (2026)','10.5281/zenodo.19397203','Síntese de 6 p. e 8 refs.; citação diz 3(2) e cabeçalho 3(3); Crossa 2017 duplicado; baixo valor como fonte'],
['GBF-052','L09',D,L,'18;16;09;19','SEM;DID','CC BY 4.0','Ciampitti, I.A.; Briat, J.-F.; Gastal, F.; Lemaire, G.','Communications Biology 5: 823 (2022)','10.1038/s42003-022-03782-2','Comentário; NUE × NNI; curva crítica estável em Festuca; volumes implausíveis nas refs. 11, 13 e 28'],
['GBF-062','L09',D,L,'09;17;20;15','SEM;DID','© Springer Nature','Khaipho-Burch, M.; Cooper, M.; Crossa, J. et al. (13 autores)','Nature 621: 470-473 (2023)','Não impresso (conferir)','Comentário; 5 critérios de validação; PDF inclui o final de outro comentário (Amgen) na p.1'],
['GBF-017','L09',D,L,'08;18;13;10;16','EXP;DID;CAS','PAB/Embrapa acesso aberto; licença não impressa','DoVale, J.C.; Fritsche-Neto, R.; Bermudez, F.; Miranda, G.V.','Pesquisa Agropecuária Brasileira 47(3): 385-392 (2012)','Não impresso (conferir)','MPS ≡ EUN em dose fixa (h², CV e LRT idênticos; rg=1,00); interação "simples" contradiz a análise conjunta; Spearman mal grafado'],
['GBF-057','L09',D,L,'10;11;09','EXP;CAS','Licença não impressa (conferir)','Alvino, F.C.G.; Lacerda, R.R.A.; Alves, L.S. et al. (11 autores)','Rev. Fac. Cienc. Agrar. UNCuyo 55(1): 126-139 (2023)','Não impresso (conferir)','Trilha genotípica com 8 genótipos e 12 variáveis; r(FL,DAFFH)=−1 implícito; PP = GY + SS; VG e H² conferidos'],
['GBF-037','L09',D,L,'01;15;14;18','REV','MDPI CC BY (confirmar)','Nawaz, M.A.; Chung, G.','Genes 11(11): 1255 (2020)','10.3390/genes11111255','Editorial; camada de texto duplicada; meta de 2,4% sem "ao ano"'],
['GBF-060','L09',D,L,'14;17;05;15;06','REV;DID','CC BY 4.0','Cortés, A.J.; Du, H.','Int. J. Mol. Sci. 24: 9977 (2023)','10.3390/ijms24129977','Editorial; tipologia de 31 estudos (Tab. 1); introgressão sorgo→arroz exige escrutínio; autocitação'],
['GBF-061','L09',D,L,'16;14;15;12','REV;DID','MDPI CC BY (confirmar)','Cortés, A.J.; Castillejo, M.Á.; Yockteng, R.','Agronomy 13: 1401 (2023)','10.3390/agronomy13051401','Editorial; Fig. 1 camadas ômicas; caso de aveia forrageira (pureza por SNP); especulação sobre AGI'],
['GBF-027','L09',D,L,'20;05;01','EXP;DID','CC BY-NC-ND 4.0','Shelton, A.C.; Tracy, W.F.','Crop Science 57: 1823-1835 (2017)','10.2135/cropsci2016.11.0961','Levantamento n=192; logits conferidos; condicionais invertidas no texto (64,0%; 47,9%); royalties 12,8% × 12,3%'],
]
with open(p,'a',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter=';')
    for r in R: assert len(r)==len(hdr); w.writerow(r)
rows=list(csv.reader(open(p,encoding='utf-8-sig'),delimiter=';'))
print(len(rows)-1)
