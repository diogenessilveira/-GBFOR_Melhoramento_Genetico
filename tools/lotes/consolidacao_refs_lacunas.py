import csv
P='/mnt/project-files/gbfor/02_bancos/referencias_recomendadas.csv'
h=next(csv.reader(open(P,encoding='utf-8-sig'),delimiter=';'))
S='Recomendada para forrageiras (lacuna da consolidação); metadados e DOI conferidos no PubMed em 2026-12-07; NÃO está no acervo; não lida'
rows=[
['Conner, J.A.; Mookkan, M.; Huo, H.; Chae, K.; Ozias-Akins, P.','2015','A parthenogenesis gene of apomict origin elicits embryo formation from unfertilized eggs in a sexual plant','Proc. Natl. Acad. Sci. USA 112(36):11205–11210; doi:10.1073/pnas.1505856112','06;17;19','Lacuna 06: base molecular da partenogênese (PsASGR-BBML) em Pennisetum/Cenchrus',S],
['Worthington, M.; Heffelfinger, C.; Bernal, D. et al.','2016','A parthenogenesis gene candidate and evidence for segmental allopolyploidy in apomictic Brachiaria decumbens','Genetics 203(3):1117–1132; doi:10.1534/genetics.116.190314','06;14;19','Lacuna 06/14: ASGR mapeada e marcador diagnóstico do modo reprodutivo em Brachiaria e P. maximum',S],
['Worthington, M.; Ebina, M.; Yamanaka, N. et al.','2019','Translocation of a parthenogenesis gene candidate to an alternate carrier chromosome in apomictic Brachiaria humidicola','BMC Genomics 20:41; doi:10.1186/s12864-018-5392-4','06;14;19','Lacuna 06/14: conservação da ASGR-BBML em U. humidicola hexaploide',S],
['Ferreira, R.C.U.; Moraes, A.C.L.; Chiari, L.; Simeão, R.M.; Vigna, B.B.Z.; Souza, A.P.','2021','An overview of the genetics and genomics of the Urochloa species most commonly used in pastures','Front. Plant Sci. 12:770461; doi:10.3389/fpls.2021.770461','19;14;06;15','Lacuna 19a: revisão de genética e genômica de Urochloa (quatro espécies principais)',S],
['Tomaszewska, P.; Vorontsova, M.S.; Renvoize, S.A. et al.','2023','Complex polyploid and hybrid species in an apomictic and sexual tropical forage grass group: genomic composition and evolution in Urochloa (Brachiaria) species','Ann. Bot. 131(1):87–108; doi:10.1093/aob/mcab147','03;05;06;19','Lacuna 05/06: ploidia de 362 acessos e composição genômica para escolha de genitores',S],
['Moraes, A.C.L.; Mollinari, M.; Ferreira, R.C.U. et al.','2023','Advances in genomic characterization of Urochloa humidicola: exploring polyploid inheritance and apomixis','Theor. Appl. Genet. 136(11):238; doi:10.1007/s00122-023-04485-w','06;14;19','Lacuna 14: mapa com dosagem alélica em hexaploide e herança poliploide',S],
['Simeão, R.; Barrios, S.C.L.; Meireles, K.G.X. et al.','2026','Leveraging a SNP-based genomic relationship matrix to enhance GWAS for spittlebug resistance and mode of reproduction in tetraploid Urochloa hybrids','Mol. Breed. 46(12):120; doi:10.1007/s11032-026-01740-y','15;18;06;19','Lacuna 15 (forrageiras): matriz G com dosagem, correção de pedigree e GWAS em Urochloa',S],
['Nazzicari, N.; Franguelli, N.; Ferrari, B.; Pecetti, L.; Annicchiarico, P.','2024','The effect of genome parametrization and SNP marker subsetting on genomic selection in autotetraploid alfalfa','Genes 15(4):449; doi:10.3390/genes15040449','15;06;19','Lacuna 19b: seleção genômica em leguminosa autotetraploide (parametrização da dosagem)',S],
['Medina, C.A.; Hawkins, C.; Liu, X.-P.; Peel, M.; Yu, L.-X.','2020','Genome-wide association and prediction of traits related to salt tolerance in autotetraploid alfalfa (Medicago sativa L.)','Int. J. Mol. Sci. 21(9):3361; doi:10.3390/ijms21093361','15;18;19','Lacuna 18/19b: GWAS e GS para estresse abiótico em alfafa',S],
]
with open(P,'a',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter=';')
    for r in rows: assert len(r)==len(h); w.writerow(r)
print(len(rows))
