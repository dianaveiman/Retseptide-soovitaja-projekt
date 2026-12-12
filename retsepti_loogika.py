"""Retsepti soovitaja abifunktsioonid (lõppversioon).

See moodul ei loo graafilist akent: siin asub retseptide otsimise
ja filtreerimise loogika, mida kasutajaliides impordib.
Andmed loetakse failist Retseptid.json ning tulemused antakse
kasutajaliidesele tagasi Pythoni loendite, hulkade ja sõnastikena.

Funktsioonid:
- loe_retseptid: retseptide andmete lugemine JSON-failist;
- leia_puuduvad_koostisosad: vajalike ja valitud toodete vahe;
- otsi_retsepte: soovitused koos puuduvate toodete arvuga;
- filtreeri_kategooria_järgi: valitud toidukategooria retseptid;
- leia_toiteväärtus: salvestatud ligikaudne toiteväärtus.
"""

import json


def loe_retseptid(failinimi):
    """Loeb JSON-failist retseptid ja tagastab need järjendina."""
    with open(failinimi, encoding="utf-8") as fail:
        retseptid = json.load(fail)

    return retseptid


def leia_puuduvad_koostisosad(retsept, valitud):
    """Tagastab koostisosad, mida kasutajal valitud toodete hulgas pole."""
    
    # Eemaldame korduvad nimed hulga abil, sest iga toode loeb ühe korra
    vajalikud = set()

    for koostisosa in retsept["koostisosad"]:
        vajalikud.add(koostisosa["nimi"])

    # Hulkade vahe jätab alles vaid kasutajal puuduvad koostisosad
    puuduvad = vajalikud.difference(valitud)

    return puuduvad


def otsi_retsepte(retseptid, valitud, lubatud_puudu=5):
    """Leiab sobivad retseptid ja järjestab need puuduvate toodete arvu järgi.
    Tulemus sisaldab paare: (puuduvate koostisosade arv, retsept).
    """
    sobivad = []

    # Vaatame kõik retseptid ükshaaval läbi
    for retsept in retseptid:
        puuduvad = leia_puuduvad_koostisosad(retsept, valitud)

        # Eraldi hulk on vajalik vähemalt ühe ühise toote leidmiseks
        vajalikud = set()

        for koostisosa in retsept["koostisosad"]:
            vajalikud.add(koostisosa["nimi"])

        # Mõlemad tingimused peavad täituma: kattuvus ja puuduvate piir
        if vajalikud.intersection(valitud) and len(puuduvad) <= lubatud_puudu:
            sobivad.append((len(puuduvad), retsept))

    # Sorteerime tulemused kasvavalt puuduvate koostisosade arvu järgi.
    # x[0] on paari esimene element ehk puuduvate koostisosade arv
    sobivad.sort(key=lambda x: x[0])

    return sobivad

def filtreeri_kategooria_järgi(retseptid, kategooria):
    """Tagastab retseptid, mille kategooriate loendis on valitud kategooria."""
    sobivad = []

    for retsept in retseptid:
        # Ühel retseptil võib olla mitu kategooriat
        if kategooria in retsept["kategooria"]:
            sobivad.append(retsept)

    return sobivad


def leia_toiteväärtus(retsept):
    """Tagastab retsepti ligikaudse toiteväärtuse ühe portsjoni kohta."""
    return retsept["toitevaartus"]
