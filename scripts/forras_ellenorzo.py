#!/usr/bin/env python3
"""A forrástár ellenőrzése a FORRÁS kapu feltételei szerint.

Offline a szerkezetet és a belső összhangot vizsgálja. Az azonosítók élő feloldásához
--online kell; ha a hálózat nem engedi, a szkript ezt kimondja, és NEM állítja, hogy
a forrás létezik. Használat:

    python scripts/forras_ellenorzo.py futas/<azonosito>/forrastar.json
    python scripts/forras_ellenorzo.py futas/<azonosito>/forrastar.json --terv futas/<azonosito>/terv.json
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kozos import Jelentes, betolt  # noqa: E402

ALLAPOTOK = {"feloldott", "ellenorizendo", "elutasitott"}
PRIORITASOK = {"P0", "P1"}
DOI = re.compile(r"^10\.\d{4,9}/\S+$")


def ellenoriz(forrastar, terv=None, online=False):
    j = Jelentes("FORRÁS")
    forrasok = forrastar.get("forrasok", [])
    if not forrasok:
        j.E("forrastar.json", "egyetlen forrás sincs felvéve")
        return j

    idk = set()
    for f in forrasok:
        fid = f.get("id", "<id nélkül>")
        if fid in idk:
            j.E(fid, "ismétlődő azonosító")
        idk.add(fid)

        allapot = f.get("allapot")
        prioritas = f.get("prioritas")
        if allapot not in ALLAPOTOK:
            j.E(fid, f"ismeretlen állapot: {allapot!r} (érvényes: {', '.join(sorted(ALLAPOTOK))})")
        if prioritas not in PRIORITASOK:
            j.E(fid, f"ismeretlen prioritás: {prioritas!r}")

        for mezo in ("cim", "ev", "tipus", "mit_tamaszt_ala"):
            if not f.get(mezo):
                j.J(fid, f"kitöltetlen mező: {mezo}")

        azon = f.get("azonosito") or {}
        ertek = (azon.get("ertek") or "").strip()
        if prioritas == "P0":
            if allapot != "feloldott":
                j.E(fid, f"P0 forrás állapota {allapot!r} – a kapu csak feloldott P0-t enged át")
            if not ertek:
                j.E(fid, "P0 forrás azonosító nélkül")
        elif allapot == "feloldott" and not ertek:
            j.J(fid, "feloldottként jelölt forrás azonosító nélkül")

        if azon.get("tipus") == "doi" and ertek and not DOI.match(ertek):
            j.J(fid, f"a DOI formátuma nem szabályos: {ertek!r}")

        if allapot == "elutasitott" and f.get("felhasznalas"):
            j.E(fid, "elutasított forráshoz felhasználás van rendelve")
        if allapot != "elutasitott" and not f.get("felhasznalas"):
            j.J(fid, "nincs megadva, melyik fejezet hivatkozza (felhasznalas)")

    if terv:
        igenyek = {
            i.get("id")
            for fej in terv.get("fejezetek", [])
            for i in fej.get("forrasigeny", [])
        }
        lefedett = {f.get("forrasigeny_id") for f in forrasok}
        lefedett |= {n.get("forrasigeny_id") for n in forrastar.get("nem_talalt", [])}
        hianyzo = sorted(x for x in igenyek - lefedett if x)
        for h in hianyzo:
            j.J(h, "forrásigényhez se forrás, se nem_talalt sor nem tartozik")

    if online:
        j.M("az --online feloldás ebben a környezetben nem futott; az azonosítók "
            "létezése nem ellenőrzött")
    else:
        ell = sum(1 for f in forrasok if f.get("allapot") == "ellenorizendo")
        j.M(f"{len(forrasok)} forrás, ebből {sum(1 for f in forrasok if f.get('prioritas') == 'P0')} "
            f"P0 és {ell} ellenőrizendő; az azonosítók élő feloldása nem futott (--online)")
    return j


def main():
    p = argparse.ArgumentParser(description="Forrástár ellenőrzése (FORRÁS kapu)")
    p.add_argument("forrastar")
    p.add_argument("--terv", help="terv.json a forrásigények lefedésének ellenőrzéséhez")
    p.add_argument("--online", action="store_true", help="azonosítók élő feloldása (hálózat kell)")
    a = p.parse_args()
    terv = betolt(a.terv, "terv") if a.terv else None
    sys.exit(ellenoriz(betolt(a.forrastar, "forrástár"), terv, a.online).kiir())


if __name__ == "__main__":
    main()
