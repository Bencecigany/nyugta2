hossz=30

def nyugta():
    diszsor("*")
    szovegkozepre("Nyugta")
    diszsor("*")
    tetelar("tetel1", 1234,)
    tetelar("tetel2", 45)
    tetelar("tetel3", 232)
    diszsor("=")
    er=osszeg(1234,45,232)
    tetelar("osszeg:",er)
    tetelar("Szervízdíj:",er/10)
    diszsor("=")
    fizetendo(er,er/10)
    tetelar("fizetendő:",fizetendo(er,er/10))
    diszsor("-")
    datum_nev("-----",    "-----")
    datum_nev("Datum ",nev="Név")
    diszsor("*")
    szovegkozepre("CÉG")
    diszsor("*")
def diszsor(kar:str="*"):
      print(kar*hossz)

def szovegkozepre(felirat:str):
     print(f"*{felirat:^{hossz-2}}*")

def tetelar(tetel:str,ar:float, penznem:str="Ft"):
     hossz2=hossz-len(tetel)-len(penznem)
     print(f"{tetel} {ar:>{hossz2}}{penznem}")

def osszeg(ar1:float,ar2:float,ar3:float):
     eredmeny=ar1+ar2+ar3
     return eredmeny

def fizetendo(osszeg:float, szervizdij:float):
     fizetendo=osszeg+szervizdij
     return fizetendo

def datum_nev(datum:str, nev:str):
    hossz3=hossz-len(datum)-len(nev)
    print(f"{datum} {nev:>{hossz3}}")