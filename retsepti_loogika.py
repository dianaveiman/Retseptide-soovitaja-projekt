"""Retsepti soovitaja abifunktsioonid.

See fail sisaldab retseptide lugemise, otsimise, filtreerimise
ja toitevaartuse kuvamiseks vajalikke funktsioone.
Graafiline kasutajaliides asub eraldi failis main.py.
"""

import json


def loe_retseptid(failinimi):
    """Loeb JSON-failist retseptid ja tagastab need järjendina."""
    with open(failinimi, encoding="utf-8") as fail:
        retseptid = json.load(fail)

    return retseptid


def leia_puuduvad_koostisosad(retsept, valitud):
    """Tagastab koostisosad, mida kasutajal valitud toodete hulgas pole."""
    vajalikud = set()

    for koostisosa in retsept["koostisosad"]:
        vajalikud.add(koostisosa["nimi"])

    puuduvad = vajalikud.difference(valitud)

    return puuduvad


def otsi_retsepte(retseptid, valitud, lubatud_puudu=5):
    """Leiab sobivad retseptid ja järjestab need puuduvate toodete arvu järgi.
    Tulemus sisaldab paare: (puuduvate koostisosade arv, retsept).
    """
    sobivad = []

    # Vaatame kõik retseptid ükshaaval läbi.
    for retsept in retseptid:
        puuduvad = leia_puuduvad_koostisosad(retsept, valitud)

        vajalikud = set()

        for koostisosa in retsept["koostisosad"]:
            vajalikud.add(koostisosa["nimi"])

        if vajalikud.intersection(valitud) and len(puuduvad) <= lubatud_puudu:
            sobivad.append((len(puuduvad), retsept))

    # Sorteerime tulemused kasvavalt puuduvate koostisosade arvu järgi.
    sobivad.sort(key=lambda x: x[0])

    return sobivad

def filtreeri_kategooria_järgi(retseptid, kategooria):
    """Tagastab retseptid, mille kategooriate loendis on valitud kategooria."""
    sobivad = []

    for retsept in retseptid:
        # Ühel retseptil võib olla mitu kategooriat.
        if kategooria in retsept["kategooria"]:
            sobivad.append(retsept)

    return sobivad


def leia_toiteväärtus(retsept):
    """Tagastab retsepti ligikaudse toiteväärtuse ühe portsjoni kohta."""
    return retsept["toitevaartus"]
