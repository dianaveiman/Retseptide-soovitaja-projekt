"""Retsepti soovitaja (beetaversioon)

Programm aitab kasutajal leida sobivaid toite 20 retsepti hulgast.
Retsepte saab otsida nime, toidukategooria ja kodus olemasolevate
koostisosade järgi. Programm näitab puuduvaid koostisosi, retsepti
valmistamisjuhendit, fotot ning ligikaudset toiteväärtust portsjoni kohta.

Autorid: Naomi Maria Šamber ja Diana Veiman

Failide seosed:
1. lõppversioon.py: Tkinteri graafiline kasutajaliides.
2. Retseptid.json: retseptide andmed, koostisosad ja toiteväärtus.
3. retsepti_loogika.py: retseptide lugemine, otsimine ja filtreerimine.
4. pildid/<id>.jpg: retseptide illustratsioonid.

Kasutatud allikad: 
1. https://docs.python.org/3/
2. https://www.w3schools.com/python/default.asp
3. https://www.geeksforgeeks.org/python/python-programming-language-tutorial/
4. https://www.pythontutorial.net/tkinter/tkinter-command/
5. Retseptide ja fotode allikad on koondatud projekti README-faili.
...

Käivitamiseks on vaja Pythonit koos tkinteri ja Pillow teegiga.
Andmefail ja pildikaust peavad asuma programmi käivituskohast
leitavas projektikaustas (vt suhtelisi failiteid allpool).
"""

import json
import tkinter as tk
import os
from PIL import Image, ImageOps, ImageTk

# Abifunktsioonid imporditakse eraldi moodulist, et otsinguloogikat mitte dubleerida
from retsepti_loogika import (
    loe_retseptid,
    leia_puuduvad_koostisosad,
    otsi_retsepte,
    filtreeri_kategooria_järgi,
    leia_toiteväärtus
)

# Kasutajaliidese värvide, fontide ja retseptipiltide seadistused
TAUSTA_VÄRV = "#FFF5F3"
KASTIDE_TAUST = "#BC827D"
AKTSENT = "#E65555"

FONT_PEALKIRI = ("Arial", 20, "bold")
FONT_ALAPEALKIRI = ("Arial", 12, "bold")
FONT_TAVALINE = ("Arial", 11)

KATEGOORIAD = ['Kõik', 'Hommikusöök', 'Lõunasöök', 'Õhtusöök', 'Magustoit']

BAAS_KAUST = os.path.dirname(os.path.abspath(__file__))
PILTIDE_KAUST = os.path.join(BAAS_KAUST, "pildid")
PILDI_SUURUS = (80, 80)
DETAILSE_PILDI_SUURUS = (200, 200)


class RetseptiRakendus:
    """Retsepti soovitaja peaaken koos otsingu ja koostisosade valikuga."""

    def __init__(self, root):
        """Loob põhiakna: päis, otsinguriba, koostisosade nupp ja kaartide vaade."""
        self.root = root
        self.root.title("Retsepti soovitaja")
        self.root.geometry("700x700")
        self.root.configure(bg=TAUSTA_VÄRV)

        self.retseptid = loe_retseptid(os.path.join(BAAS_KAUST, "Retseptid.json"))

        self.lubatud_puudu = 5
        self.valitud_koostisosad = {}
        self.kategooria_valimine = tk.StringVar(value="Kõik")
        self.pildid = {}
        self.suured_pildid = {}

        # Iga retsepti ID-ga seotud pilt talletatakse kahes suuruses
        # Kui pildifail puudub, kuvatakse hiljem asendustekst
        for retsept in self.retseptid:
            tee = os.path.join(PILTIDE_KAUST, f"{retsept['id']}.jpg")
            try:
                originaal = Image.open(tee)
                self.pildid[retsept['id']] = ImageTk.PhotoImage(ImageOps.fit(originaal, PILDI_SUURUS))
                self.suured_pildid[retsept['id']] = ImageTk.PhotoImage(ImageOps.fit(originaal, DETAILSE_PILDI_SUURUS))
            except OSError:
                self.pildid[retsept['id']] = None
                self.suured_pildid[retsept['id']] = None

        # --- Ülemine päis ---

        päis_frame = tk.Frame(root, bg=KASTIDE_TAUST, height=70)
        päis_frame.pack(fill="x", padx=20, pady=20)
        päis_frame.pack_propagate(False)

        pealkirja_label = tk.Label(päis_frame, text="Retsepti soovitaja", fg="white", bg=KASTIDE_TAUST, font=FONT_PEALKIRI)
        pealkirja_label.pack(side="left", padx=20)

        # --- Otsingu rida ja menüünupp ---

        otsing_frame = tk.Frame(root, bg=TAUSTA_VÄRV)
        otsing_frame.pack(fill="x", padx=20, pady=(0, 10))

        self.otsing_entry = tk.Entry(otsing_frame, fg="gray", bg="white", relief="solid", insertbackground="black", bd=1)
        
        self.otsing_entry.insert(0, "Otsi...")
        self.otsing_entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 10))
        self.otsing_entry.bind("<FocusIn>", self.kustuta_placeholder)
        self.otsing_entry.bind("<KeyRelease>", lambda e: self.uuenda_tulemusi())

        menüü_nupp = tk.Button(otsing_frame, text="x", fg="black", bg=AKTSENT, width=3, relief="flat", cursor="hand2", command=self.ava_menüü)
        menüü_nupp.pack(side="right")
        
        # --- Koostisosade valimise nupp ---
    
        koostisosade_nupp = tk.Button(root, text="Vali koostisosad", bg=AKTSENT, fg="black", activeforeground="black", relief="flat", cursor="hand2", command=self.ava_koostisosade_aken)
        koostisosade_nupp.pack(pady=(0, 10))

        # --- Kategooriate filter ---

        kategooria_frame = tk.Frame(root, bg=TAUSTA_VÄRV)
        kategooria_frame.pack(pady=(0, 10))

        for nimi in KATEGOORIAD:
            tk.Radiobutton(kategooria_frame, text=nimi, value=nimi, variable=self.kategooria_valimine, command=self.uuenda_tulemusi, bg=TAUSTA_VÄRV, fg='black', activebackground=TAUSTA_VÄRV, activeforeground='black', selectcolor=TAUSTA_VÄRV, font=FONT_TAVALINE).pack(side='left', padx=5)
    
        # --- Koostisosade paneel peaaknas ---
    
        self.koostisosade_paneel = tk.Frame(root, bg=TAUSTA_VÄRV)
        
        self.paneel_nahtav = False 

        # --- Keritav kaartide vaade ---

        kerimisriba_konteiner = tk.Frame(root, bg=TAUSTA_VÄRV)
        kerimisriba_konteiner.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # Canvas ja sisemine Frame moodustavad keritava retseptikaartide ala
        self.vaadatav = tk.Canvas(kerimisriba_konteiner, bg=TAUSTA_VÄRV, highlightthickness=0)
        kerimisriba = tk.Scrollbar(kerimisriba_konteiner, orient="vertical", command=self.vaadatav.yview)
        self.keritav_kast = tk.Frame(self.vaadatav, bg=TAUSTA_VÄRV)

        self.keritav_kast.bind("<Configure>", lambda e: self.vaadatav.configure(scrollregion=self.vaadatav.bbox("all")))

        self.kaardi_aken = self.vaadatav.create_window((0, 0), window=self.keritav_kast, anchor="nw")
        self.vaadatav.bind("<Configure>", lambda e: self.vaadatav.itemconfigure(self.kaardi_aken, width=e.width))
    
        self.vaadatav.configure(yscrollcommand=kerimisriba.set)

        self.vaadatav.pack(side="left", fill="both", expand=True)
        kerimisriba.pack(side="right", fill="y")
        
        
        # --- Võimaldab retsepte hiireratta või puuteplaadiga kerida ---
        self.vaadatav.bind_all("<MouseWheel>", self.keri_retsepte)

        self.kuva_kaardid(self.retseptid)
    
    
    def keri_retsepte(self, event):
        """Kerib retseptide nimekirja hiire või puuteplaadiga."""
        self.vaadatav.yview_scroll(int(-event.delta / 120), "units")

    def kustuta_placeholder(self, event):
        """Kustutab otsinguväljalt vihjeteksti "Otsi...", kui kasutaja sellele klõpsab."""
        if self.otsing_entry.get() == "Otsi...":
            self.otsing_entry.delete(0, tk.END)
            self.otsing_entry.config(fg="black")

    def ava_menüü(self):
        """Tühjendab otsinguvälja ja kuvab uuesti kõik retseptid."""
        self.otsing_entry.delete(0, tk.END)
        self.kategooria_valimine.set('Kõik')
        for muutuja in self.valitud_koostisosad.values():
            muutuja.set(False)
        self.uuenda_tulemusi()
        
    def ava_koostisosade_aken(self):
        """Näitab või peidab koostisosade valiku paneeli.
        Esimesel avamisel luuakse paneel ning koostisosade ruudustik koos otsingunupuga."""
        
        # Kui paneel on juba avatud, peidame selle ja säilitame valikud
        if self.paneel_nahtav:
            self.koostisosade_paneel.pack_forget()
            self.paneel_nahtav = False
            return
        
        # Korduval avamisel näitame olemasolevat paneeli uuesti,
        # et kasutaja varem märgitud koostisosad ei kaoks
        if self.koostisosade_paneel.winfo_children():
            self.koostisosade_paneel.pack(fill="x", padx=20, pady=(0, 10), before=self.vaadatav.master)
            self.paneel_nahtav = True
            return
        
        self.koostisosade_paneel.pack(fill="x", padx=20, pady=(0, 10), before=self.vaadatav.master)
        
        self.paneel_nahtav = True
            
        pealkiri = tk.Label(self.koostisosade_paneel, text="Vali kodus olemasolevad toiduained:", bg=TAUSTA_VÄRV, fg="black")
        pealkiri.pack(pady=10)
        
        # Otsingunupp asub koostisosade nimekirja kohal
        otsi_nupp = tk.Button(self.koostisosade_paneel, text="Otsi retsepte", fg="black", command=self.otsi_valitud_koostisosadega)
        otsi_nupp.pack(pady=10)

        veergude_arv = 4
        
        # Otsinguväli koostisosade leidmiseks
        self.koostisosa_otsing = tk.Entry(self.koostisosade_paneel, bg="white", fg="black", insertbackground="black")
        self.koostisosa_otsing.pack(fill="x", padx=20, pady=10)

        # Uuendame koostisosade nimekirja kirjutamise ajal
        self.koostisosa_otsing.bind("<KeyRelease>", self.filtreeri_koostisosi)

        # Salvestame koostisosade ruudustiku
        self.ruudustik_raam = tk.Frame(self.koostisosade_paneel, bg=TAUSTA_VÄRV)
        self.ruudustik_raam.pack(fill="x", padx=10)

        for veerg in range(veergude_arv):
            self.ruudustik_raam.columnconfigure(veerg, weight=1, uniform="koostisosa")

        # Koostisosade kogumine JSON-failist
        # Hulgaga eemaldame eri retseptides korduvad koostisosade nimed
        koostisosad = set()

        for retsept in self.retseptid:
            for koostisosa in retsept["koostisosad"]:
                koostisosad.add(koostisosa["nimi"])

        koostisosad = sorted(koostisosad, key=str.lower)
        
        # Salvestame kõikide koostisosade nimed
        self.koostisosad = koostisosad
        
        # Loome muutujad koostisosade valikute salvestamiseks
        self.valitud_koostisosad = {}

        for nimi in self.koostisosad:
            self.valitud_koostisosad[nimi] = tk.BooleanVar(value=False)

        # Kuvame alguses kõik koostisosad
        self.kuva_koostisosad(self.koostisosad)

    def puuduvate_arv(self, paar):
        """Tagastab paari (puuduvate arv, retsept) esimese elemendi sorteerimiseks."""
        return paar[0]

    
    def otsi_valitud_koostisosadega(self):
        """Otsib retsepte ja peidab koostisosade paneeli."""

        # Uuendame retseptide nimekirja
        self.uuenda_tulemusi()

        # Peidame koostisosade paneeli pärast otsingut
        self.koostisosade_paneel.pack_forget()
        self.paneel_nahtav = False

        # Liigume retseptide nimekirja algusesse
        self.vaadatav.yview_moveto(0)

    
    def kuva_koostisosad(self, koostisosad):
        """Kuvab etteantud koostisosad valikuruudustikus."""

        # Eemaldame vanad märkeruudud
        for widget in self.ruudustik_raam.winfo_children():
            widget.destroy()

        veergude_arv = 4
        rida = 0
        veerg = 0

        # Loome märkeruudud nähtavate koostisosade jaoks
        for nimi in koostisosad:
            valik = tk.Checkbutton(
                self.ruudustik_raam,
                text=nimi,
                variable=self.valitud_koostisosad[nimi],
                bg=TAUSTA_VÄRV,
                fg="black",
                activebackground=TAUSTA_VÄRV,
                activeforeground="black",
                anchor="w",
                font=FONT_TAVALINE
            )

            valik.grid(row=rida, column=veerg, sticky="w", padx=5, pady=2)

            veerg += 1

            if veerg == veergude_arv:
                veerg = 0
                rida += 1

    def filtreeri_koostisosi(self, event):
        """Otsib koostisosi nime järgi."""

        # Suur- ja väiketähed ei mõjuta toiduaine otsingut
        otsitav = self.koostisosa_otsing.get().strip().lower()

        # Leiame kõik otsingutekstile vastavad koostisosad
        leitud = []

        for nimi in self.koostisosad:
            if otsitav in nimi.lower():
                leitud.append(nimi)

        # Kuvame ainult sobivad koostisosad
        self.kuva_koostisosad(leitud)

    def uuenda_tulemusi(self):
        """Filtreerib retseptid nime, kategooria ja koostisosade järgi."""

        # Saame otsinguväljale sisestatud teksti
        otsitav = self.otsing_entry.get().strip().lower()

        if otsitav == "otsi...":
            otsitav = ""

        # Saame kasutaja valitud kategooria
        kategooria = self.kategooria_valimine.get()

        # Kogume valitud koostisosad hulka
        valitud = set()

        for nimi, muutuja in self.valitud_koostisosad.items():
            if muutuja.get():
                valitud.add(nimi)
        
        # Rakendame filtreid järjest: nimi, kategooria, koostisosad.
        # Iga järgnev filter kasutab eelmise tulemusi
        retseptid = self.retseptid

        # Otsime retsepte nime järgi
        if otsitav:
            leitud = []

            for retsept in retseptid:
                if otsitav in retsept["nimi"].lower():
                    leitud.append(retsept)

            retseptid = leitud

        # Filtreerime kategooria järgi
        if kategooria != "Kõik":
            retseptid = filtreeri_kategooria_järgi(
                retseptid, kategooria
            )
       
        # Sõnastik seob retsepti ID puuduva toiduainete nimekirjaga,
        # mida kuva_kaardid kasutab kaartidel lisainfo näitamiseks
        puuduvad_sõnastik = {}

        # Otsime retsepte valitud koostisosade järgi
        if valitud:
            # Eraldi moodul järjestab soovitused puuduvate toodete arvu järgi
            # ning välistab retseptid ilma ühegi kattuva koostisosata
            sobivad = otsi_retsepte(
                retseptid, valitud, self.lubatud_puudu
            )

            leitud_retseptid = []

            for puuduvate_arv, retsept in sobivad:
                leitud_retseptid.append(retsept)

                puuduvad = leia_puuduvad_koostisosad(
                    retsept, valitud
                )

                puuduvad_sõnastik[retsept["id"]] = sorted(puuduvad)

        else:
            leitud_retseptid = retseptid

        # Kuvame leitud retseptid
        self.kuva_kaardid(
            leitud_retseptid, puuduvad_sõnastik
        )
    
    # Uuendab kaardivaadet peale iga otsingut
    def kuva_kaardid(self, retseptid_list, puuduvad=None):
        """Kuvab antud retseptid klõpsatavate kaartidena."""
        if puuduvad is None:
            puuduvad = {}

        for widget in self.keritav_kast.winfo_children():
            widget.destroy()

        if not retseptid_list:
            tk.Label(self.keritav_kast, text="Ühtegi retsepti ei leitud. Proovi filtreid muuta.", bg=TAUSTA_VÄRV, wraplength=400, fg="gray").pack(pady=20)
            return
        
        # Iga retsept esitatakse eraldi klõpsatava kaardina
        for retsept in retseptid_list:

            klõpsatav_kast = tk.Frame(self.keritav_kast, bg=KASTIDE_TAUST, highlightbackground=AKTSENT, highlightthickness=1, cursor="hand2")
            klõpsatav_kast.pack(fill="x", pady=8, ipadx=5, ipady=5)
            # Vaikimisi argumendiga r=retsept säilib just selle kaardi retsept
            # ka siis, kui tsükkel on edasi liikunud
            klõpsatav_kast.bind("<Button-1>", lambda e, r=retsept: self.ava_detailaken(r))

            # Pealkiri + lühikirjeldus
            vasak_pool = tk.Frame(klõpsatav_kast, bg=KASTIDE_TAUST)
            vasak_pool.pack(side="left", fill="both", expand=True, padx=12, pady=12)
            vasak_pool.bind("<Button-1>", lambda e, r=retsept: self.ava_detailaken(r))

            retsepti_header = tk.Frame(vasak_pool, bg=AKTSENT)
            retsepti_header.pack(fill="x", pady=(0, 8))

            retsepti_nimi = tk.Label(retsepti_header, text=retsept.get('nimi', 'Retsept'), fg="white", wraplength=250, justify="left", anchor="w", bg=AKTSENT, cursor="hand2", font=FONT_ALAPEALKIRI)
            retsepti_nimi.pack(fill="x", padx=8, pady=6)
            retsepti_nimi.bind("<Button-1>", lambda e, r=retsept: self.ava_detailaken(r))

            # Lühike kirjeldus
            kirjelduse_tekst = (retsept.get('kirjeldus', f"Portsjonid: {retsept.get('portsioonid', 'Pole märgitud')}"))
            lbl_kirjeldus = tk.Label(vasak_pool, text=kirjelduse_tekst, bg=KASTIDE_TAUST, fg="white", justify="left", anchor="w", wraplength=420, cursor="hand2", font=FONT_TAVALINE)
            lbl_kirjeldus.pack(fill="x")
            lbl_kirjeldus.bind("<Button-1>", lambda e, r=retsept: self.ava_detailaken(r))

            # Puudu olevate koostisosade kuvamine
            if retsept['id'] in puuduvad:
                puudu = puuduvad[retsept['id']]
                if puudu:
                    puudu_tekst = 'Puudu: ' + ', '.join(puudu)
                else:
                    puudu_tekst = 'Kõik koostisosad on olemas!'

                lbl_puudu = tk.Label(vasak_pool, text=puudu_tekst, bg=KASTIDE_TAUST, fg='white', justify='left', anchor='w', wraplength=420, cursor='hand2', font=FONT_TAVALINE)
                lbl_puudu.pack(fill='x', pady=(4, 0))
                lbl_puudu.bind('<Button-1>', lambda e, r=retsept: self.ava_detailaken(r))

            # Pildiala
            parem_pool = tk.Frame(klõpsatav_kast, bg=AKTSENT, width=80, height=80, cursor="hand2")
            parem_pool.pack(side="right", padx=12, pady=12)
            parem_pool.pack_propagate(False)
            parem_pool.bind("<Button-1>", lambda e, r=retsept: self.ava_detailaken(r))

            pilt = self.pildid[retsept['id']]

            if pilt is not None:
                lbl_pilt = tk.Label(parem_pool, image=pilt, bg=AKTSENT, cursor="hand2")
            else: 
                lbl_pilt = tk.Label(parem_pool, text='*pilt*', fg='white', bg=AKTSENT, cursor='hand2')

            lbl_pilt.pack(expand=True)
            lbl_pilt.bind('<Button-1>', lambda e, r=retsept: self.ava_detailaken(r))

    def ava_detailaken(self, retsept):
        """Kuvab retsepti kirjelduse, koostisosad ja valmistamisjuhise."""
        for widget in self.keritav_kast.winfo_children():
            widget.destroy()
            
        tagasi_nupp = tk.Button(self.keritav_kast, text="Tagasi retseptide juurde", fg="black", command=self.uuenda_tulemusi)
        tagasi_nupp.pack(pady=10)
        
        # Retsepti pealkiri
        retsepti_pealkiri = tk.Label(self.keritav_kast, text=retsept["nimi"], bg=TAUSTA_VÄRV, fg="black", font=("Arial", 18, "bold"), wraplength=450)
        retsepti_pealkiri.pack(pady=15)

        # Sisu tekstiala
        sisu_frame = tk.Frame(self.keritav_kast, bg=KASTIDE_TAUST, highlightbackground=AKTSENT, highlightthickness=1)
        sisu_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        pilt = self.suured_pildid[retsept['id']]

        if pilt is not None:
            lbl_detailvaate_pilt = tk.Label(sisu_frame, image=pilt, bg=KASTIDE_TAUST)
        else:
            lbl_detailvaate_pilt = tk.Label(sisu_frame, text='*pilt*', fg='white', bg=KASTIDE_TAUST)

        lbl_detailvaate_pilt.pack(side='right', anchor='n', padx=15, pady=15)

        tekstikast = tk.Text(sisu_frame, wrap="word", bg=KASTIDE_TAUST, bd=0, padx=15, pady=15)
        tekstikast.pack(fill="both", expand=True)

        # Erinevad tekstid
        tekstikast.tag_configure("pealkiri", font=FONT_ALAPEALKIRI)
        tekstikast.tag_configure("tavaline", font=FONT_TAVALINE)

        # Info: portsjonid ja kategooria
        kategooriad = ', '.join(retsept['kategooria'])
        tekstikast.insert(tk.END, "Info:\n", "pealkiri")
        tekstikast.insert(tk.END, f"Portsjonid: {retsept['portsioonid']}\n" f"Kategooria: {kategooriad}\n\n", "tavaline")

        # Toiteväärtus
        # Toiteväärtus on ligikaudne ja antud ühe portsjoni kohta
        toit = retsept['toitevaartus']
        tekstikast.insert(tk.END, 'Toiteväärtus (1 portsjon):\n', "pealkiri")
        tekstikast.insert(
            tk.END,
             f" - Kalorid: {toit['kalorid']} kcal\n"
            f" - Valgud: {toit['valgud']} g\n"
            f" - Rasvad: {toit['rasvad']} g\n"
            f" - Süsivesikud: {toit['süsivesikud']} g\n\n",
            "tavaline"
        )
                          
        # Koostisosad (kuna JSON-is on need objektidena: {"nimi": ..., "kogus": ..., "ühik": ...})
        tekstikast.insert(tk.END, "Koostisosad:\n", "pealkiri")
        for aine in retsept.get('koostisosad', []):
            nimi = aine.get('nimi', '')
            kogus = aine.get('kogus', '')
            ühik = aine.get('ühik', '')
            tekstikast.insert(tk.END, f" - {nimi}: {kogus} {ühik}\n", "tavaline")

        # Valmistamisjuhis (kuna JSON-is on see nimega 'valmistamine' ja kujul list ridadest)
        tekstikast.insert(tk.END, "\nValmistamisjuhis:\n", "pealkiri")
        juhised = retsept.get('valmistamine', [])
        if isinstance(juhised, list):
            for samm_nr, samm in enumerate(juhised, 1):
                tekstikast.insert(tk.END, f"{samm_nr}. {samm}\n", "tavaline")
        else:
            tekstikast.insert(tk.END, f"{juhised}\n", "tavaline")
        
        # Muudame tekstikasti ainult lugemiseks, et kasutaja ei muudaks retsepti
        tekstikast.config(state="disabled")


def main():
    """Käitab retsepti soovitaja rakenduse."""
    root = tk.Tk()
    app = RetseptiRakendus(root)
    root.mainloop()


if __name__ == "__main__":
    main()
    
