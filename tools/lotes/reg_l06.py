import csv
p='/mnt/project-files/gbfor/00_inventario/registro_leitura.csv'
hdr=next(csv.reader(open(p,encoding='utf-8-sig'),delimiter=';'))
L='Lido integralmente'; D='2026-12-07'
R=[
['GBF-008','L06',D,L,'03;06;08;05;14','CLA;SEM;DID','© Kluwer Academic Publishers','Allard, R.W.','Euphytica 92: 1-11 (1996)','Não impresso (conferir)','Conclusões genômicas extrapoladas de aloenzimas; 200 × 150 gerações; data "1930" implausível; Schwartz 1960 com volume 88; Turesson truncado'],
['GBF-003','L06',D,L,'05;18;03;07;06','CLA;SEM;DID;CAS','© American Genetic Association/OUP','Allard, R.W.','Journal of Heredity 81(1): 1-6 (1990)','Não impresso (conferir)','Dados resumidos de trabalhos anteriores sem estatística; ref. 21 "Webster RF"; texto das p. 3–4 duplicado na extração; 3^29 e 53 raças conferidos'],
['GBF-026','L06',D,L,'05;03;20','SEM;REP;DID','CC BY 4.0','Khoury, C.K.; Achicanoy, H.A.; Bjorkman, A.D. et al. (16 autores)','Proc. R. Soc. B 283: 20160792 (2016)','10.1098/rspb.2016.0792','Suplemento S1–S8 ausente; métrica conservadora; Harlan 1951 com volume "8"; exemplo do México conferido'],
['GBF-038','L06',D,L,'03;15;17;05;06','REV;REP;DID','CC BY 4.0','Turner-Hissong, S.D.; Mabry, M.E.; Beissinger, T.M.; Ross-Ibarra, J.; Pires, J.C.','Current Opinion in Plant Biology 54: 93-100 (2020)','10.1016/j.pbi.2020.03.003','Revisão curta; carga genética por predição in silico; ref. 59 com volume "6" (provável 36)'],
['GBF-043','L06',D,L,'05;07;20;19','REV;CAS','© Elsevier (cópia ResearchGate)','Joshi, D.C.; Meena, R.P.; Chandora, R.','Millets and Pseudo Cereals, cap. 3, p. 19-31 (2021)','10.1016/B978-0-12-820089-6.00003-3','Primeiro autor é Joshi (inventário dizia Meena); quinoa como C. album; E. esculenta × E. frumentacea trocados; contagens inconsistentes; título promete mais do que entrega'],
['GBF-044','L06',D,L,'05;07;08;14;18','REV;DID;MET','CC BY (Frontiers)','Pratap, A.; Das, A.; Kumar, S.; Gupta, S.','Frontiers in Plant Science 11: 589189 (2021)','10.3389/fpls.2020.589189','Contagens de cultivares divergem entre resumo e corpo (7×6 mungo; 3×5 urd); P. fulvum RC1F3 × RC2F6; Fig. 1 conferida em imagem'],
['GBF-035','L06',D,L,'15;14;16;01','REV;DID','CC BY 4.0','Kim, K.D.; Kang, Y.; Kim, C.','Plants 9(11): 1454 (2020)','10.3390/plants9111454','Camada de texto duplicada; erros factuais (Sanger 1997; RAPD; "true negatives"); afirmações exageradas sobre GS'],
['GBF-056','L06',D,L,'14;07;15;18','REV;DID','© Elsevier (cópia ResearchGate)','Vishwakarma, M.K.; Yadav, P.S.; Rai, V.P.; Kumar, U.; Joshi, A.K.','Relationship Between Microbes and the Environment..., v. 1, cap. 14, p. 303-335 (2022)','10.1016/B978-0-323-89938-3.00014-1','AFLP/RFLP descritos com erro; benefícios da GS exagerados; Swarna-Sub1 atribuída a Nandi 1997; fórmula de RPG conferida'],
['GBF-047','L06',D,L,'10;15;09;16;18','REV;DID;REP','CC BY 4.0','Sinha, P.; Singh, V.K.; Bohra, A.; Kumar, A.; Reif, J.C.; Varshney, R.K.','Theoretical and Applied Genetics (2021, online first)','10.1007/s00122-021-03847-6','r = √h² generalizado; definição de S errada; ">10 loci"; contradição h² × t; lista de referências confirmou Cooper et al. 2020 Crop Sci 60:582–604 (GBF-034 corrigida)'],
['GBF-036','L06',D,L,'11;01;17;07;08','REV;DID','© Cell Press/Elsevier','Liu, S.; Zhang, M.; Feng, F.; Tian, Z.','Molecular Plant 13: 688-697 (2020)','10.1016/j.molp.2020.03.002','Texto contradiz a própria Fig. 1B (produtividade da soja dobrou); Correns "1990"; colchicina como mutagênico; ideótipo baseado em ensaios não representativos'],
['GBF-021','L06',D,L,'02;07;09;19','EXP;DID;CAS','Acesso aberto (SciELO); licença não impressa','Valentini, A.P.F.; Pellizzaro, K.; Pacheco, M.T.; Federizzi, L.C.','Crop Breeding and Applied Biotechnology 14: 116-123 (2014)','10.1590/1984-70332014v14n2a20','χ² F2 e F3 conferidos; sobrevivência de 33% enviesa Classe VI; contagens texto × Tabela 3 divergem (44/43; 32/33); legenda "P = Proportion"'],
['GBF-018','L06',D,L,'10;09;04;07','EXP;DID;CAS','Acesso aberto (UFC/SciELO); licença não impressa','Silva, M.G.M.; Viana, A.P.; Amaral Júnior, A.T.; Gonçalves, L.S.A.; Reis, R.V.','Revista Ciência Agronômica 43(3): 493-499 (2012)','Não impresso (conferir)','Equações em imagem reconstruídas e conferidas; testemunhas dentro da variância de progênies (143 GL); CVe interpretado como nº de genes; um ambiente'],
]
with open(p,'a',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter=';')
    for r in R: assert len(r)==len(hdr); w.writerow(r)
rows=list(csv.reader(open(p,encoding='utf-8-sig'),delimiter=';'))
print(len(rows)-1, sum(1 for r in rows[1:] if r[3]==L))
