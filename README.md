RETSEPTIDE SOOVITAJA 

Autorid: Naomi Maria Šamber ja Diana Veiman

1. PROJEKTI KIRJELDUS

Retsepti soovitaja on Pythoni programmeerimiskeeles loodud graafilise kasutajaliidesega rakendus, mis aitab kasutajal otsustada, mida süüa valmistada.

Programmi eesmärk on pakkuda retsepte kasutaja kodus olemasolevate koostisosade põhjal. Kasutaja saab otsida retsepte ka nime järgi ning filtreerida neid toidukategooriate alusel.

Rakendus sisaldab 20 retsepti. Iga retsepti kohta on esitatud koostisosad koos koguste ja mõõtühikutega, valmistamisjuhised, portsjonite arv, kategooriad, pilt ning ligikaudne toiteväärtus ühe portsjoni kohta.

2. PROGRAMMI VÕIMALUSED

- Retseptide sirvimine: kasutaja saab vaadata kõiki 20 retsepti koos piltide ja lühikese infoga.
- Otsimine nime järgi: otsinguväljale saab sisestada retsepti nime või osa sellest.
- Koostisosade valimine: kasutaja saab märkida, millised toiduained tal kodus olemas on.
- Koostisosade otsing: koostisosi saab nime järgi otsida, et neid oleks lihtsam leida. Varem tehtud valikud säilivad.
- Sobivate retseptide leidmine: programm võrdleb valitud koostisosi retseptides vajalike koostisosadega.
- Puuduvate koostisosade kuvamine: programm näitab, milliseid toiduaineid on retsepti valmistamiseks veel vaja.
- Retseptide järjestamine: leitud retseptid järjestatakse puuduvate koostisosade arvu järgi, alustades kõige sobivamatest.
- Kategooriate järgi filtreerimine: retsepte saab otsida kategooriates Hommikusöök, Lõunasöök, Õhtusöök ja Magustoit. Üks retsept võib kuuluda mitmesse kategooriasse.
- Filtrite kombineerimine: nime-, kategooria- ja koostisosade otsingut saab kasutada koos.
- Retsepti detailvaade: kasutaja näeb valmistamisjuhiseid, koostisosi, portsjonite arvu ja ligikaudset toiteväärtust.
- Filtrite lähtestamine: otsingu- ja koostisosade valikuid saab tühistada

3. KASUTATUD PROGRAMMID/TEHNOLOOGIAD

Programmi koostamisel on kasutatud järgmisi tehnoloogiaid:

1) Python – programmi põhikeel.
2) Tkinter – graafilise kasutajaliidese loomine.
3) JSON – retseptide andmete salvestamine ja lugemine.
4) Pillow (PIL) – retseptipiltide avamine ja kuvamine.
5) GitHub – projektifailide hoidmine ja koostöö.

4. PROJEKTI FAILIDE ÜLESEHITUS

lõppversioon.py 
|
retsepti_loogika.py
|
Retseptid.json
|
pildid/ 1.jpg; 2.jpg; ...; 20.jpg

**lõppversioon.py**

Programmi põhifail, mis sisaldab Tkinteri abil loodud graafilist kasutajaliidest. See vastutab akna, nuppude, otsinguväljade, koostisosade valiku, retseptikaartide ja detailvaate kuvamise eest.

**retsepti_loogika.py**

Sisaldab retseptide töötlemiseks vajalikke abifunktsioone:

- loe_retseptid(): loeb retseptid JSON-failist.
- leia_puuduvad_koostisosad(): leiab retsepti valmistamiseks puuduvad koostisosad.
- otsi_retsepte(): otsib ja järjestab sobivad retseptid.
- filtreeri_kategooria_järgi(): filtreerib retseptid valitud kategooria alusel.
- leia_toiteväärtus(): tagastab retsepti ligikaudse toiteväärtuse.

**Retseptid.json**

Sisaldab 20 retsepti andmeid. Igal retseptil on ID, nimi, portsjonite arv, üks või mitu kategooriat, koostisosade loend, valmistamisjuhised ning ligikaudne toiteväärtus.

**pildid/**

Sisaldab retseptide fotosid JPG-vormingus. Pildifaili number vastab retsepti ID-le JSON-failis.

5. RETSEPTIDE ALLIKAD

Retseptide andmebaasi koostamisel kasutasime internetis avaldatud retsepte. Kohandasime neid programmi jaoks, ühtlustades koostisosade nimetusi ning kirjutades valmistamisjuhised eesti keeles.

1) Pannkoogid – https://www.kedem.ru/recipe/bakery/blini/klassicheskie-tonkie-bliny-na-moloke/
2) Praemunad – https://food.ru/recipes/67573-prostaja-jaichnica-glazunja
3) Omlett – https://food.ru/recipes/2628-omlet-na-skovorode
4) Köögiviljasalat – https://food.ru/recipes/232502-salat-s-ogurczami-pomidorami-i-smetanoj-1729537058
5) Sõrnikud – https://food.ru/recipes/92073-klassicheskie-syrniki-s-mukoi
6) Pasta Bolognese – https://food.ru/recipes/116704-pasta-boloneze-1645190540
7) Makaronid hakklihaga – https://food.ru/recipes/117209-nastoiashchie-makarony-po-flotski-1645281341
8) Kotletid kartulipüreega – https://food.ru/recipes/252399-klassicheskie-kotlety-s-dobavleniem-khleba-i-kartofelnym-piure-1747419492
9) Kartulivorm hakklihaga – https://food.ru/recipes/191148-zapekanka-s-farshem
10) Kanaplov – https://food.ru/recipes/180361-plov-s-kuritsei-1691005669
11) Frikadellisupp - https://art-lunch.ru/recipe/sup-s-frikadelkami_foto/
12) New York juustukook - https://art-lunch.ru/recipe/cheesecake_new_york_foto/
13) Pasta Carbonara - https://art-lunch.ru/recipe/pasta-karbonara_foto/
14) Kartulipannkoogid juustuga - https://art-lunch.ru/recipe/kartofelnye-oladi-s-syrom_foto/
15) Kuumad juustuvõileivad - https://art-lunch.ru/recipe/gorjachie-buterbrody-s-syrom_foto/
16) Seene-kreemsupp - https://art-lunch.ru/recipe/gribnoj-krem-sup_foto/
17) Kana-enchiladad - https://www.gastronom.ru/recipe/35201/enchiladas-s-kuricej
18) Puuviljasalat - https://art-lunch.ru/recipe/fruktovyj-salat_foto/
19) Mustika-tiramisu - https://art-lunch.ru/recipe/chernichnyj-tiramisu_foto/
20) Kaeraküpsised - https://art-lunch.ru/recipe/ovsjanoe-pechene_foto/ 

6. PILTIDE ALLIKAD

Retseptide illustreerimiseks on kasutatud pilte vabalt kasutatavaid fotosid pakkuvatelt veebilehtedelt:
- https://pixabay.com/
- https://www.pexels.com/

7. KASUTATUD PROGRAMMEERIMISALLIKAD

- Python Documentation – https://docs.python.org/3/
- W3Schools Python Tutorial – https://www.w3schools.com/python/default.asp
- GeeksforGeeks Python – https://www.geeksforgeeks.org/python/python-programming-language-tutorial/
- Python Tutorial: Tkinter – https://www.pythontutorial.net/tkinter/tkinter-command/

8. TEHISARU KASUTAMINE

Projekti arendamisel kasutasime ChatGPT-d abivahendina. Tehisaru aitas meil paremini mõista Pythoni koodi, leida võimalikke programmeerimisvigu ning pakkus lahendusi programmi funktsioonide loomiseks ja täiustamiseks.

Kasutasime ChatGPT abi peamiselt järgmistes tegevustes:

1) Retseptide andmete tõlkimine ja toiteväärtuse arvutamine. ChatGPT aitas tõlkida koostisosade nimetusi ning kõigi retseptide valmistamisjuhiseid eesti keelde. Lisaks aitas ChatGPT arvutada iga roa ligikaudse toiteväärtuse ühe portsjoni kohta, sealhulgas kalorite, valkude, rasvade ja süsivesikute koguse.
2) Programmi funktsioonide arendamine ja selgitamine, eelkõige retseptide otsimine valitud koostisosade järgi, puuduvate koostisosade leidmine ning retseptide filtreerimine kategooriate alusel.
3) Tkinteri graafilise kasutajaliidese täiustamine, näiteks retseptide loendi puuteplaadiga kerimise võimaluse lisamine.
4) Programmeerimisvigade leidmine ja parandamine, näiteks failide importimise, f-sõnedes jutumärkide kasutamise ning programmi erinevates operatsioonisüsteemides töötamisega seotud probleemid.
5) Koodi kommentaaride täiustamine, et programmi ülesehitus ja funktsioonide eesmärgid oleksid paremini mõistetavad.

Me ei kasutanud tehisaru pakutud lahendusi ilma neid kontrollimata. Testisime koodi iseseisvalt Thonny keskkonnas, parandasime tekkinud vigu ja kohandasime pakutud lahendusi vastavalt oma programmi vajadustele.

Projekti arendamise käigus õppisime paremini kasutama JSON-faile, sõnastikke, hulki, funktsioone, mooduleid ja Tkinteri võimalusi. Samuti mõistsime, kui oluline on programmi eri osi eraldi testida ning kuidas ühendada mitmes failis paiknev kood üheks töötavaks rakenduseks.
