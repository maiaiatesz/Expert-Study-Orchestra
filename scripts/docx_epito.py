#!/usr/bin/env python3
"""Leadható Word-dokumentum előállítása a munkaváltozatból (KIADÁS kapu).

Feloldja az {Axxx} és [Fxxx] jelöléseket, forrásjegyzéket épít a tényleges
hivatkozásokból, listázza a nyitott tételeket, és kiadási jegyzőkönyvet ír.
A kiadás megáll, ha egy jelölés nem oldható fel: üres vagy becsült értéket nem ír be.

    python scripts/docx_epito.py futas/<azonosito>/tanulmany.md -o futas/<azonosito>/tanulmany.docx

python-docx kell hozzá:  pip install python-docx
"""
import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kozos import (ADAT_JELOLES, FORRAS_JELOLES, NYITOTT_JELOLES,  # noqa: E402
                   betolt, hiba, szoveg)

CIMKE = re.compile(r"\[(TÉNY|ÉRTELMEZÉS|KÖVETKEZTETÉS|AJÁNLÁS|ELLENŐRIZENDŐ)\]\s*")
CIMSOR = re.compile(r"^(#{1,4})\s+(.*)$")
FELSOROLAS = re.compile(r"^\s*[-*]\s+(.*)$")
SZAMOZOTT = re.compile(r"^\s*(\d+)\.\s+(.*)$")


def szam_formatum(ertek, tizedesjel=",", ezres=" "):
    if isinstance(ertek, bool) or ertek is None:
        return str(ertek)
    if isinstance(ertek, int):
        s = f"{ertek:,}".replace(",", "\u0000")
        return s.replace("\u0000", ezres)
    if isinstance(ertek, float):
        egesz, _, tort = f"{ertek:,.10f}".rstrip("0").rstrip(".").partition(".")
        egesz = egesz.replace(",", "\u0000").replace("\u0000", ezres)
        return f"{egesz}{tizedesjel}{tort}" if tort else egesz
    return str(ertek)


def hivatkozas_szoveg(forras, stilus):
    szerzo = (forras.get("szerzo") or forras.get("kiado") or "n. a.").split(";")[0].strip()
    ev = forras.get("ev") or "n. a."
    if stilus == "szamozott":
        return None  # a hívó számoz
    return f"({szerzo}, {ev})"


def jegyzek_sor(forras):
    reszek = []
    if forras.get("szerzo"):
        reszek.append(forras["szerzo"])
    if forras.get("ev"):
        reszek.append(f"({forras['ev']})")
    if forras.get("cim"):
        reszek.append(f"{forras['cim']}.")
    if forras.get("kiado"):
        reszek.append(f"{forras['kiado']}.")
    azon = forras.get("azonosito") or {}
    if azon.get("ertek"):
        if azon.get("tipus") == "doi":
            reszek.append(f"https://doi.org/{azon['ertek']}")
        else:
            reszek.append(str(azon["ertek"]))
    sor = " ".join(reszek)
    if forras.get("allapot") == "ellenorizendo":
        sor += "  [ellenőrizendő]"
    return sor


def feloldas(tartalom, adatok, forrasok, profil):
    """Visszaadja a feloldott szöveget, a felhasznált forrásokat és a hibákat."""
    hibak = []
    tizedesjel = profil.get("tizedesjel", ",")
    ezres = profil.get("ezres_csoportosito", " ")
    stilus = profil.get("hivatkozasi_stilus", "szerzo_ev")
    hasznalt, sorszamok = [], {}

    def adat_csere(m):
        aid = f"A{m.group(1)}"
        a = adatok.get(aid)
        if not a:
            hibak.append(f"{{{aid}}} jelölésnek nincs adattári sora")
            return m.group(0)
        if a.get("ertek") is None:
            hibak.append(f"{aid} értéke üres")
            return m.group(0)
        egyseg = a.get("mertekegyseg") or ""
        ertek = szam_formatum(a["ertek"], tizedesjel, ezres)
        if egyseg == "%":
            return f"{ertek}%"
        return f"{ertek} {egyseg}".rstrip(" ")

    def forras_csere(m):
        fid = f"F{m.group(1)}"
        f = forrasok.get(fid)
        if not f:
            hibak.append(f"[{fid}] hivatkozásnak nincs forrástári sora")
            return m.group(0)
        if f.get("allapot") == "elutasitott":
            hibak.append(f"[{fid}] elutasított forrás, a szöveg mégis hivatkozik rá")
            return m.group(0)
        if fid not in sorszamok:
            sorszamok[fid] = len(sorszamok) + 1
            hasznalt.append(f)
        if stilus == "szamozott":
            return f"[{sorszamok[fid]}]"
        return hivatkozas_szoveg(f, stilus)

    kesz = ADAT_JELOLES.sub(adat_csere, tartalom)
    kesz = FORRAS_JELOLES.sub(forras_csere, kesz)
    return kesz, hasznalt, hibak


def docx_ir(tartalom, kimenet, profil, jegyzek, nyitott):
    try:
        from docx import Document
        from docx.shared import Pt
    except ImportError:
        hiba("a python-docx nincs telepítve: pip install python-docx")

    d = Document()
    stilus = d.styles["Normal"]
    stilus.font.name = profil.get("betutipus", "Calibri")
    stilus.font.size = Pt(profil.get("betumeret", 11))

    tabla_sorok = []

    def tabla_kiir():
        if not tabla_sorok:
            return
        fej = [c.strip() for c in tabla_sorok[0].strip("|").split("|")]
        sorok = [[c.strip() for c in s.strip("|").split("|")] for s in tabla_sorok[1:]]
        t = d.add_table(rows=1, cols=len(fej))
        t.style = "Light Grid Accent 1"
        for i, c in enumerate(fej):
            t.rows[0].cells[i].text = c
        for sor in sorok:
            cellak = t.add_row().cells
            for i, c in enumerate(sor[:len(fej)]):
                cellak[i].text = c
        tabla_sorok.clear()

    kodblokkban = False
    bekezdes = []

    def bekezdes_kiir():
        # A markdownban üres sor választja a bekezdéseket; a sortöréssel tördelt
        # sorok egy bekezdéshez tartoznak, ezért összevonjuk őket.
        if bekezdes:
            d.add_paragraph(" ".join(bekezdes))
            bekezdes.clear()

    for sor in tartalom.splitlines():
        if sor.strip().startswith("```"):
            kodblokkban = not kodblokkban
            continue
        if kodblokkban:
            continue
        if sor.lstrip().startswith("|"):
            bekezdes_kiir()
            if not re.match(r"^\s*\|[\s:|-]+\|\s*$", sor):
                tabla_sorok.append(sor)
            continue
        if tabla_sorok:
            tabla_kiir()
        m = CIMSOR.match(sor)
        if m:
            bekezdes_kiir()
            d.add_heading(m.group(2).strip(), level=min(len(m.group(1)), 4))
            continue
        m = FELSOROLAS.match(sor)
        if m:
            bekezdes_kiir()
            d.add_paragraph(m.group(1).strip(), style="List Bullet")
            continue
        m = SZAMOZOTT.match(sor)
        if m:
            bekezdes_kiir()
            d.add_paragraph(m.group(2).strip(), style="List Number")
            continue
        if sor.strip():
            bekezdes.append(sor.strip())
        else:
            bekezdes_kiir()
    bekezdes_kiir()
    tabla_kiir()

    if jegyzek:
        d.add_page_break()
        d.add_heading("Felhasznált források", level=1)
        for i, f in enumerate(jegyzek, 1):
            elotag = f"[{i}] " if profil.get("hivatkozasi_stilus") == "szamozott" else ""
            d.add_paragraph(f"{elotag}{jegyzek_sor(f)}")

    if nyitott:
        d.add_heading("Nyitott tételek", level=1)
        for n in nyitott:
            d.add_paragraph(n.strip(), style="List Bullet")

    d.save(kimenet)


def main():
    p = argparse.ArgumentParser(description="docx előállítása a munkaváltozatból")
    p.add_argument("szoveg_fajl")
    p.add_argument("-o", "--kimenet", required=True)
    p.add_argument("--adattar")
    p.add_argument("--forrastar")
    p.add_argument("--profil")
    p.add_argument("--cimkek", choices=["elhagy", "megtart"], default="elhagy")
    p.add_argument("--jegyzokonyv", help="kiadási jegyzőkönyv útvonala")
    a = p.parse_args()

    d = Path(a.szoveg_fajl).parent
    adattar = betolt(a.adattar or d / "adattar.json", "adattár")
    forrastar = betolt(a.forrastar or d / "forrastar.json", "forrástár")
    profil_ut = Path(a.profil) if a.profil else d / "megrendelo.json"
    profil = betolt(profil_ut, "megrendelői profil") if profil_ut.exists() else {}

    tartalom = szoveg(a.szoveg_fajl)
    nyitott = [m.strip() for m in NYITOTT_JELOLES.findall(tartalom)]
    tartalom = NYITOTT_JELOLES.sub("", tartalom)
    if a.cimkek == "elhagy":
        tartalom = CIMKE.sub("", tartalom)

    adatok = {x.get("id"): x for x in adattar.get("adatok", [])}
    forrasok = {x.get("id"): x for x in forrastar.get("forrasok", [])}
    kesz, hasznalt, hibak = feloldas(tartalom, adatok, forrasok, profil)

    if hibak:
        print("A kiadás megáll, mert feloldatlan jelölés van:", file=sys.stderr)
        for h in hibak:
            print(f"  - {h}", file=sys.stderr)
        sys.exit(1)

    docx_ir(kesz, a.kimenet, profil, hasznalt, nyitott)

    jk = {
        "futas": adattar.get("futas") or forrastar.get("futas"),
        "kiadas_ideje": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "forras_osszesen": len(forrasok),
        "ebbol_P0": sum(1 for f in forrasok.values() if f.get("prioritas") == "P0"),
        "ellenorizendo": sum(1 for f in forrasok.values() if f.get("allapot") == "ellenorizendo"),
        "hivatkozott_forras": len(hasznalt),
        "adat_osszesen": len(adatok),
        "fel_nem_oldott_jeloles": 0,
        "nyitott_tetelek": nyitott,
        "kimenet": str(a.kimenet),
        "szakertoi_jovahagyas": {"nev": None, "datum": None},
    }
    if a.jegyzokonyv:
        Path(a.jegyzokonyv).write_text(
            json.dumps(jk, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"kész: {a.kimenet}")
    print(f"  hivatkozott forrás: {jk['hivatkozott_forras']} / {jk['forras_osszesen']}")
    print(f"  feloldott adatjelölés: {len(adatok)} adattári sorból")
    if nyitott:
        print(f"  nyitott tétel: {len(nyitott)} (a dokumentum végén listázva)")
    print("  a dokumentum munkaváltozat, amíg a szakértő jóvá nem hagyja")


if __name__ == "__main__":
    main()
