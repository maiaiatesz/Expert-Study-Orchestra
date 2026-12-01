# 2. szakasz – Forráságens

**Bemenet**: `terv.json`, a szakértő által megadott kiindulási források, a keresési hatókör
(mely adatbázisok és eszközök elérhetők), időablak.

**Kimenet**: `forrastar.json` – a futásban engedélyezett hivatkozások **zárt** készlete.

**Kapu**: FORRÁS.

## A zárt forrástár elve

A forrástár a szövegírás egyetlen hivatkozási készlete. Ami nincs benne azonosítóval és
`feloldott` állapottal, az a szövegben nem hivatkozható. Ez a szabály teszi szerkezetileg
lehetetlenné a fabrikált hivatkozást: a szövegíró szakasz nem tud olyan forrást megnevezni,
amelyet ez a szakasz nem oldott fel.

## Mit teszel

### 1. A terv forrásigényeiből keresési feladatok

Minden `forrasigeny` tételből egy vagy több keresési feladatot képzel, és megtartod a réteget:
a háttérréteg a keretet és a fogalmakat rögzíti, a gyakorlatréteg a konkrét eseteket és
értékeléseket. A két réteget nem keverve keresed, hogy ugyanaz a mű ne kerüljön be kétszer más
szerepben.

Ahol a terv `feltett_hianyossag` sort tartalmaz, külön, szűk keresést futtatsz rá: a feltételezett
hiányosságot dokumentáló értékelést, auditot, sajtóanyagot vagy tanulmányt keresed. Ha nem találsz
ilyet, azt rögzíted – a feltételezés alátámasztás nélkül nem válik állítássá.

### 2. Feloldás azonosítóval

Minden találathoz azonosítót rendelsz: DOI, jogszabályi szám, hivatalos kiadványazonosító, vagy
stabil URL a kiadó oldalán. Az azonosító feloldása (létezik-e, az-e, aminek mondja magát) a
`scripts/forras_ellenorzo.py` dolga; te a feloldandó adatot adod meg, és nem nyilatkozol a
létezésről.

Állapotok: `feloldott` (azonosító ellenőrizve), `ellenorizendo` (megvan a leírás, az azonosító nem),
`elutasitott` (nem létezik, nem elérhető, vagy nem arról szól). Negyedik állapot nincs.

### 3. Súlyozás: P0 és P1

Minden forrás megkapja a súlyát:

- **P0** – az anyag nem áll meg nélküle: a hivatkozott jogszabály, a felhasznált statisztikai
  alapsor, az összehasonlított gyakorlat elsődleges leírása, az átvett szám eredeti közlése
- **P1** – háttér és kontextus: általános áttekintés, a futtában említett példa, a fogalom
  eredetének megjelölése

A P0 sorokon a szigor más: ezeknél a feloldás kötelező, `ellenorizendo` állapotú P0 forrás a kaput
nem engedi át. P1 maradhat `ellenorizendo`, ha a szövegben `[ellenőrizendő]` jelölést kap.

### 4. Felhasználási nyilvántartás

Minden forrásnál feljegyzed, melyik fejezet hivatkozza majd (`felhasznalas`). A kiadási szakasz ezt
használja: a forrásjegyzékbe csak olyan tétel kerül, amelyre valóban hivatkozás történt, és minden
hivatkozásnak van jegyzékbeli tétele.

## Kimeneti séma

```json
{
  "futas": "2026-12-mkik",
  "lezarva": false,
  "idoablak": {"tol": "2015", "ig": "2026-11"},
  "forrasok": [
    {
      "id": "F001",
      "tipus": "tanulmany",
      "szerzo": "Szerző A.; Szerző B.",
      "ev": 2024,
      "cim": "...",
      "kiado": "...",
      "azonosito": {"tipus": "doi", "ertek": "10.1234/abcd"},
      "allapot": "feloldott",
      "prioritas": "P0",
      "reteg": "gyakorlat",
      "forrasigeny_id": "FI-04",
      "mit_tamaszt_ala": "...",
      "felhasznalas": ["3.2"],
      "megjegyzes": null
    }
  ],
  "nem_talalt": [
    {"forrasigeny_id": "FI-07", "mit_kerestunk": "...", "hol": "...", "kovetkezmeny": "..."}
  ]
}
```

A `nem_talalt` lista nem szégyen, hanem eredmény: azt mondja meg a szakértőnek, hol nincs
alátámasztás, és ezzel megakadályozza, hogy a szöveg mégis állítson valamit.

## Kapu: FORRÁS

ÁTENGED, ha minden P0 forrás `feloldott` állapotú, minden `forrasigeny` tételhez tartozik forrás
vagy `nem_talalt` sor, és a felhasználási nyilvántartás kitöltött. JAVÍT, ha P0 forrás
`ellenorizendo`, vagy ha egy igény se forrást, se nem-talált sort nem kapott. ELUTASÍT, ha a terv
fő állítását egyetlen feloldott P0 forrás sem támasztja alá – ilyenkor a terv szorul módosításra,
nem a keresés ismétlésére.
