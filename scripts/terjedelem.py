#!/usr/bin/env python3
"""Terjedelem-ellenőrzés a tervhez és a megrendelői korláthoz (KIADÁS kapu).

    python scripts/terjedelem.py futas/<azonosito>/tanulmany.md --terv futas/<azonosito>/terv.json
    python scripts/terjedelem.py futas/<azonosito>/tanulmany.md --szo-korlat 9000
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kozos import Jelentes, betolt, szoveg  # noqa: E402

CIMSOR = re.compile(r"^(#{1,4})\s+(?:(\d+(?:\.\d+)*)\.?\s+)?(.*)$")
# Egy A4 oldal kb. ennyi szó 11 pontos szedéssel, 1,15 sorköszel, ábrák nélkül.
SZO_PER_OLDAL = 380


def szoszam(szakasz_szoveg):
    tiszta = re.sub(r"```.*?```", " ", szakasz_szoveg, flags=re.S)
    tiszta = re.sub(r"\[F\d+\]|\{A\d+\}|\[NYITOTT:[^\]]*\]", " ", tiszta)
    tiszta = re.sub(r"\[(TÉNY|ÉRTELMEZÉS|KÖVETKEZTETÉS|AJÁNLÁS|ELLENŐRIZENDŐ)\]", " ", tiszta)
    tiszta = re.sub(r"[#*_`>|-]", " ", tiszta)
    return len([w for w in tiszta.split() if any(c.isalnum() for c in w)])


def szakaszol(tartalom):
    szakaszok, jelenlegi = [], None
    for sor in tartalom.splitlines():
        m = CIMSOR.match(sor)
        if m and len(m.group(1)) <= 2:
            if jelenlegi:
                szakaszok.append(jelenlegi)
            jelenlegi = {"szam": m.group(2), "cim": m.group(3).strip(), "sorok": []}
        elif jelenlegi:
            jelenlegi["sorok"].append(sor)
    if jelenlegi:
        szakaszok.append(jelenlegi)
    for sz in szakaszok:
        sz["szo"] = szoszam("\n".join(sz["sorok"]))
    return szakaszok


def ellenoriz(utvonal, terv=None, szo_korlat=None, oldal_korlat=None):
    tartalom = szoveg(utvonal)
    j = Jelentes("KIADÁS (terjedelem)")
    szakaszok = szakaszol(tartalom)
    ossz = szoszam(tartalom)
    oldal = round(ossz / SZO_PER_OLDAL, 1)

    if szo_korlat and ossz > szo_korlat:
        j.E(Path(utvonal).name, f"{ossz} szó a {szo_korlat} szavas korláttal szemben "
                                f"({ossz - szo_korlat} szó túl)")
    if oldal_korlat and oldal > oldal_korlat:
        j.E(Path(utvonal).name, f"becsült {oldal} oldal a {oldal_korlat} oldalas korláttal szemben")

    if terv:
        tervezett = {}
        for fej in terv.get("fejezetek", []):
            if fej.get("terjedelem_szo"):
                tervezett[str(fej.get("szam"))] = (fej.get("cim"), fej["terjedelem_szo"])
        for sz in szakaszok:
            kulcs = str(sz["szam"]) if sz["szam"] else None
            if kulcs in tervezett:
                cim, cel = tervezett[kulcs]
                elteres = sz["szo"] - cel
                if abs(elteres) > max(120, 0.35 * cel):
                    j.J(f"{kulcs}. {sz['cim']}", f"{sz['szo']} szó a tervezett {cel} helyett "
                                                 f"({elteres:+d})")
        megirt = {str(sz["szam"]) for sz in szakaszok if sz["szam"]}
        for kulcs, (cim, _) in sorted(tervezett.items()):
            if kulcs not in megirt:
                j.J(f"{kulcs}. {cim}", "tervezett fejezet, a szövegben nem található")

    print(f"{'fejezet':<48}{'szó':>8}{'oldal':>8}")
    print("-" * 64)
    for sz in szakaszok:
        nev = f"{sz['szam'] + '. ' if sz['szam'] else ''}{sz['cim']}"[:46]
        print(f"{nev:<48}{sz['szo']:>8}{round(sz['szo'] / SZO_PER_OLDAL, 1):>8}")
    print("-" * 64)
    print(f"{'összesen':<48}{ossz:>8}{oldal:>8}")
    print()
    j.M(f"az oldalbecslés {SZO_PER_OLDAL} szó/oldal alapján készült, ábrák és táblázatok nélkül")
    return j


def main():
    p = argparse.ArgumentParser(description="Terjedelem-ellenőrzés")
    p.add_argument("szoveg")
    p.add_argument("--terv")
    p.add_argument("--szo-korlat", type=int)
    p.add_argument("--limit", type=float, dest="oldal_korlat", help="oldalkorlát")
    a = p.parse_args()
    terv = betolt(a.terv, "terv") if a.terv else None
    sys.exit(ellenoriz(a.szoveg, terv, a.szo_korlat, a.oldal_korlat).kiir())


if __name__ == "__main__":
    main()
