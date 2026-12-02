import json  # lõpetamata kood

def loe_retseptid(failinimi):
    with open(failinimi, encoding="utf-8") as fail:
        retseptid = json.load(fail)
        
    return retseptid

def leia_puuduvad_koostisosad(retsept, valitud):
    vajalikud = set()
    
    for koostisosa in retsept["koostisosad"]:
        vajalikud.add(koostisosa["nimi"])
        
    puuduvad = vajalikud.difference(valitud)
    
    return puuduvad

def otsi_retsepte(retseptid, valitud, lubatud_puudu=5):
    sobivad = []
    
    for retsept in retseptid:
        puuduvad = leia_puuduvad_koostisosad(retsept, valitud)
        
        vajalikud = set()
        
        for koostisosa in retsept["koostisosad"]:
            vajalikud.add(koostisosa["nimi"])
        
        if vajalikud.intersection(valitud) and len(puuduvad) <= lubatud_puudu:
            sobivad.append((len(puuduvad), retsept))
            
    sobivad.sort(key=lambda x: x[0])
    
    return sobivad

def filtreeri_kategooria_järgi(retseptid, kategooria):
    sobivad = []
    
    for retsept in retseptid:
        if kategooria in retsept["kategooria"]:
            sobivad.append(retsept)
        
    return sobivad

def leia_toiteväärtus(retsept):
    return retsept["toitevaartus"]



