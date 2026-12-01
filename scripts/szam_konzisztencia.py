#!/usr/bin/env python3
"""A szöveg és az adattár összevetése a SZÖVEG kapu feltételei szerint.

Azt vizsgálja, hogy minden szám visszakövethető-e:
  * a szövegben szereplő {Axxx} jelölésnek van-e adattári sora,
  * maradt-e jelöletlen szám a szövegben,
  * a szövegben szereplő [Fxxx] hivatkozás szerepel-e a forrástárban,
  * van-e felvett, de soha nem hivatkozott adat vagy forrás,
  * van-e feloldatlan ütközés olyan adaton, amelyet a szöveg használ.

    python scripts/szam_konzisztencia.py futas/<azonosito>/
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kozos import (ADAT_JELOLES, FORRAS_JELOLES, NYITOTT_JELOLES, SZAM,  # noqa: E402
                   SZERKEZETI, Jelentes, betolt, hiba, szoveg)


def jeloletlen_szamok(tartalom):
    """Visszaadja a jelöletlen számokat (sor, részlet) formában.

    Kiveszi a jelölések, a kódblokkok, a táblázat-elválasztók és a szerkezeti számok
    helyét, és ami szám ezek után marad, azt gyanúsnak jelöli.
    """
    talalatok = []
    kodblokkban = False
    for sorszam, sor in enumerate(tartalom.splitlines(), 1):
        if sor.strip().startswith("```"):
            kodblokkban = not kodblokkban
            continue
        if kodblokkban or sor.strip().startswith(("|---", "| ---", "#")):
            continue
        tiszta = ADAT_JELOLES.sub(" ", sor)
        tiszta = FORRAS_JELOLES.sub(" ", tiszta)
        tiszta = NYITOTT_JELOLES.sub(" ", tiszta)
        tiszta = SZERKEZETI.sub(" ", tiszta)
        for m in SZAM.finditer(tiszta):
            reszlet = tiszta[max(0, m.start() - 30):m.end() + 20].strip()
            talalatok.append((sorszam, m.group(1), reszlet))
    return talalatok


def ellenoriz(futasdir, szoveg_nev="tanulmany.md"):
    d = Path(futasdir)
    tartalom = szoveg(d / szoveg_nev)
    adattar = betolt(d / "adattar.json", "adattár")
    forrastar = betolt(d / "forrastar.json", "forrástár")

    j = Jelentes("SZÖVEG")
    adatok = {a.get("id"): a for a in adattar.get("adatok", [])}
    forrasok = {f.get("id"): f for f in forrastar.get("forrasok", [])}

    hasznalt_adat = {f"A{m.group(1)}" for m in ADAT_JELOLES.finditer(tartalom)}
    hasznalt_forras = {f"F{m.group(1)}" for m in FORRAS_JELOLES.finditer(tartalom)}

    for aid in sorted(hasznalt_adat - set(adatok)):
        j.E(szoveg_nev, f"{{{aid}}} jelölés, de nincs ilyen adattári sor")
    for fid in sorted(hasznalt_forras - set(forrasok)):
        j.E(szoveg_nev, f"[{fid}] hivatkozás, de nincs ilyen a forrástárban")

    for fid in sorted(hasznalt_forras & set(forrasok)):
        if forrasok[fid].get("allapot") == "elutasitott":
            j.E(szoveg_nev, f"[{fid}] elutasított forrásra hivatkozik")
        elif forrasok[fid].get("allapot") == "ellenorizendo":
            j.J(szoveg_nev, f"[{fid}] ellenőrizendő forrás – a szövegben [ELLENŐRIZENDŐ] "
                            "címke kell mellé")

    for aid in sorted(hasznalt_adat & set(adatok)):
        a = adatok[aid]
        if a.get("allapot") != "ellenorzott":
            j.J(szoveg_nev, f"{{{aid}}} állapota {a.get('allapot')!r}")
        if not a.get("mertekegyseg"):
            j.E(aid, "mértékegység nélküli adatra hivatkozik a szöveg")
        if a.get("mertekegyseg") == "%" and not a.get("alapsokasag"):
            j.J(aid, "arányszám alapsokaság (n) nélkül")
        if not (a.get("forras_id") or a.get("forras_leiras")):
            j.E(aid, "se forras_id, se forras_leiras")
        elif a.get("forras_id") and a["forras_id"] not in forrasok:
            j.E(aid, f"forras_id {a['forras_id']} nincs a forrástárban")

    for utk in adattar.get("utkozesek", []):
        erintett = {e.get("adat_id") for e in utk.get("ertekek", []) if e.get("adat_id")}
        if erintett & hasznalt_adat:
            j.J("adattar.json", f"a szöveg feloldatlan ütközésű adatot használ: "
                                f"{utk.get('megnevezes')}")

    jeloletlen = jeloletlen_szamok(tartalom)
    for sorszam, szam, reszlet in jeloletlen[:20]:
        j.J(f"{szoveg_nev}:{sorszam}", f"jelöletlen szám ({szam}): …{reszlet}…")
    if len(jeloletlen) > 20:
        j.M(f"további {len(jeloletlen) - 20} jelöletlen szám (a lista rövidítve)")

    nem_hasznalt_adat = sorted(set(adatok) - hasznalt_adat)
    if nem_hasznalt_adat:
        j.M(f"felvett, de nem hivatkozott adat: {', '.join(nem_hasznalt_adat)}")
    nem_hasznalt_forras = sorted(
        fid for fid, f in forrasok.items()
        if fid not in hasznalt_forras and f.get("allapot") != "elutasitott")
    if nem_hasznalt_forras:
        j.M(f"felvett, de nem hivatkozott forrás: {', '.join(nem_hasznalt_forras)}")

    nyitott = NYITOTT_JELOLES.findall(tartalom)
    if nyitott:
        j.M(f"{len(nyitott)} nyitott tétel a szövegben – a kiadási szakasz ezeket listázza")
    return j


def main():
    p = argparse.ArgumentParser(description="Szám- és hivatkozás-konzisztencia (SZÖVEG kapu)")
    p.add_argument("futasdir")
    p.add_argument("--szoveg", default="tanulmany.md")
    a = p.parse_args()
    if not Path(a.futasdir).is_dir():
        hiba(f"nem könyvtár: {a.futasdir}")
    sys.exit(ellenoriz(a.futasdir, a.szoveg).kiir())


if __name__ == "__main__":
    main()
