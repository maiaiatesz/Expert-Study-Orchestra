# Architektúra

## A futás

Egy megrendelés egy **futás**: a `futas/<azonosito>/` könyvtár tartja az állapotát. A szakaszok
ide írnak, és egymás kimenetét olvassák; a könyvtár önmagában elég ahhoz, hogy egy félbehagyott
munka folytatható legyen.

```
futas/2026-12-pelda/
  megrendelo.json          a megrendelői profil (formai és tartalmi követelmények)
  terv.json                1. szakasz: fejezetterv, adat- és forrásigények, ábraterv
  forrastar.json           2. szakasz: a futás zárt hivatkozási készlete
  adattar.json             3. szakasz: a futás zárt számkészlete
  tanulmany.md             4. szakasz: a munkaváltozat jelölésekkel
  biralat.json             5. szakasz: három bírálói jelentés és a meta-összegzés
  valtozasnaplo.json       5. szakasz: a javítási körök naplója
  tanulmany.docx           6. szakasz: a leadható dokumentum
  kiadasi_jegyzokonyv.json 6. szakasz: mi oldódott fel, mi maradt nyitva
  futas_naplo.json         kapu-döntések, átugrott kapuk, ADATMÓD
```

## A fájlok szerződései

**`megrendelo.json`** – a formai igazság egyetlen helye. A terjedelem, a fejezetrend, a hivatkozási
stílus, a tizedesjel és az ezres csoportosító innen jön; a szkriptek és a promptok ezt olvassák,
nem feltételezik.

**`terv.json`** – a fejezetek listája, fejezetenként `mit_allit`, `terjedelem_szo`, `adatigeny` és
`forrasigeny` tételekkel. A későbbi szakaszok ebből tudják, mit kell lefedni, és a terjedelem-
ellenőrzés ehhez méri a megírt fejezeteket.

**`forrastar.json`** – zárt készlet. Minden tétel: `id` (`F001`-től), típus, szerző, év, cím,
kiadó, `azonosito`, `allapot` (`feloldott` / `ellenorizendo` / `elutasitott`), `prioritas`
(`P0` / `P1`), `forrasigeny_id`, `mit_tamaszt_ala`, `felhasznalas`. A `nem_talalt` lista azt
rögzíti, mire nem találtunk forrást – ez akadályozza meg, hogy a szöveg mégis állítson valamit.

**`adattar.json`** – zárt készlet. Minden tétel: `id` (`A001`-től), megnevezés, `ertek`,
`mertekegyseg`, `alapsokasag` (arányszámnál kötelező), `idoszak`, és `forras_id` **vagy**
`forras_leiras`. Az `utkozesek` lista az ugyanarra a mennyiségre adott eltérő értékeket tartja,
feloldás nélkül: a feloldás szakértői döntés.

**`tanulmany.md`** – markdown, a szövegben `[F003]` hivatkozás- és `{A012}` számjelölésekkel,
`[TÉNY]` / `[ÉRTELMEZÉS]` / `[KÖVETKEZTETÉS]` / `[AJÁNLÁS]` / `[ELLENŐRIZENDŐ]` címkékkel, és
`[NYITOTT: ...]` tételekkel. A jelölések feloldása és a címkék eltávolítása a kiadási szakasz
dolga, nem a szövegírásé.

## Miért jelölés, és nem beírt érték

Ha a szám a szövegbe kerül, a visszakövetés emberi munkává válik: egy bírálói kérdésnél a
szakértőnek kell megkeresnie, honnan jött a 34,2%. A jelölés ezt gépi ellenőrzéssé alakítja: a
`szam_konzisztencia.py` megmondja, melyik szám nincs az adattárban, és melyik maradt jelöletlenül.
A költség egy behelyettesítési lépés a kiadásnál; a haszon az, hogy a leadott anyag védhető.

Ugyanez a logika a hivatkozásnál: a zárt forrástár nem adminisztratív teher, hanem az egyetlen
szerkezeti védelem a fabrikált hivatkozás ellen. A szövegíró szakasz nem tud olyan művet
megnevezni, amelyet a forrásszakasz nem oldott fel.

## Szkriptek

| Szkript | Mit ellenőriz | Kilépés |
|---|---|---|
| `forras_ellenorzo.py` | forrástár szerkezete, P0 feloldottság, igények lefedése | 0 = ÁTENGED |
| `szam_konzisztencia.py` | jelölések és tárak összhangja, jelöletlen számok | 0 = ÁTENGED |
| `terjedelem.py` | fejezetenkénti és teljes terjedelem a tervhez és a korláthoz | 0 = ÁTENGED |
| `docx_epito.py` | feloldás, forrásjegyzék, nyitott tételek, jegyzőkönyv | 1 = feloldatlan jelölés |

A `kozos.py` adja a jelölés-mintákat és a `Jelentes` osztályt: a kapu-ítélet (ÁTENGED / JAVÍT /
ELUTASÍT) és a bizonyíték-kiírás egy helyen van definiálva, hogy minden szkript ugyanúgy beszéljen.

## Ami szándékosan nincs

Nincs automatikus végigfutás. A szakaszok között emberi jóváhagyás van, és ez nem kényelmi
hiányosság: a szakértői felelősség oszthatatlan, és a futás minden kapuja egy olyan pont, ahol a
tévedés még javítható. Nincs beépített modellhívás sem: a promptok bármely munkamenetben
futtathatók, és a repó nem köti magát egyetlen szolgáltatóhoz.
