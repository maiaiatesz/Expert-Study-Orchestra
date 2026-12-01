---
name: szakertoi-tanulmany
description: Használd, amikor szakértői tanulmányt, szakpolitikai javaslatot, auditjelentést, megvalósíthatósági tanulmányt vagy jó gyakorlat-gyűjtést kell összeállítani megrendelésre: hat szakasz kapukkal, zárt forrás- és adattárral, docx kimenettel.
---

# Szakértői tanulmány hat szakaszban

Megrendelt szakértői anyag összeállítása úgy, hogy a leadott dokumentum minden száma és
hivatkozása egy lépésben visszakövethető legyen, és a szakmai döntések a szakértőnél maradjanak.
A munkafolyamat az `expert-study-orchestra` repó tartalmára épül.

## Előfeltételek

A repó elérhető (klónozva vagy csatolt mappában): a `promptok/`, `kapuk/`, `sablonok/` és
`scripts/` könyvtár. Ha nem elérhető, a szakaszokat nem rekonstruálod emlékezetből – ezt kimondod,
és a szakértőtől kéred a repót.

Az indításhoz kell: a megrendelés szövege, a megrendelői profil (terjedelem, fejezetrend, leadási
formátum, hivatkozási stílus), és annak a dokumentumtípusnak a megnevezése, amelyre a sablon kell.
Az adat a szakértőtől jön; az ADATMÓD a 3. szakasz elején rögzül, és a futás végéig kötelez.

A `scripts/` ellenőrzői modellkulcs nélkül futnak, Python 3.9 fölött; a docx-építéshez a
`python-docx` kell. A forrásazonosítók élő feloldása hálózatot igényel, és ha nincs, a szkript ezt
kimondja – te sem állítod, hogy egy forrás létezik.

## A hat szakasz

Egy munkamenetben egy szakaszt viszel. A szakasz promptját a `promptok/` megfelelő fájljából veszed
(a `00-keret.md` minden szakasz elé kerül), a kimenetet a futás könyvtárába írod, és a szakasz
végén a kapu ítéletét adod a `kapuk/kapuk.md` szerint. A következő szakasz a szakértő
jóváhagyásával indul.

1. **Terv** (`promptok/01-vazlat-agens.md`) → `terv.json`, TERV kapu
2. **Forrás** (`02`) → `forrastar.json`, FORRÁS kapu; a tár lezárása után nem nyitható
3. **Adat** (`03`) → `adattar.json`, ADAT kapu; itt rögzül az ADATMÓD
4. **Szövegírás** (`04`) → `tanulmany.md`, SZÖVEG kapu; fejezetenként, nem egyszerre
5. **Felülvizsgálat** (`05`) → `biralat.json` három karakterrel, majd legfeljebb három javítási kör
6. **Kiadás** (`06`) → `tanulmany.docx`, `kiadasi_jegyzokonyv.json`, KIADÁS kapu

Új futás indítása: `cp -r sablonok/_vaz futas/<azonosito>`, majd a `megrendelo.json` kitöltése.

## A két zárt készlet

A szövegben hivatkozás csak `[F003]` alakban, a forrástár azonosítójával; szám csak `{A012}`
alakban, az adattár azonosítójával. Ami nincs a tárban, az nem kerül a szövegbe: ez teszi
szerkezetileg lehetetlenné a fabrikált hivatkozást és a fedezet nélküli számot. Amihez nincs forrás
vagy adat, az `[NYITOTT: ...]` jelölést kap, és a szakértő dönt a sorsáról.

## Ellenőrzés futtatása

```bash
python scripts/forras_ellenorzo.py futas/<az>/forrastar.json --terv futas/<az>/terv.json
python scripts/szam_konzisztencia.py futas/<az>/
python scripts/terjedelem.py futas/<az>/tanulmany.md --terv futas/<az>/terv.json --limit 25
python scripts/docx_epito.py futas/<az>/tanulmany.md -o futas/<az>/tanulmany.docx \
    --jegyzokonyv futas/<az>/kiadasi_jegyzokonyv.json
```

Az ellenőrzők nem nulla hibakóddal állnak le, ha a kapu nem engedne át. A kimenetüket a kapu
bizonyítékaként idézed, nem átfogalmazva.

## Korlátok

A folyamat a visszakövethetőséget és a formai megfelelést biztosítja, nem a tartalom helyességét:
azt a szakértő és a felülvizsgálat adja. A szimulált bírálat három karakterrel sem helyettesíti a
valódi megrendelői visszajelzést. Nem számolsz a szakértő helyett, és nem gyűjtesz adatot. A
korlátok, a hatókör és a nyitott tételek kimondása minden kimenetben kötelező, és terjedelmi okból
sem hagyható el. A kész dokumentum munkaváltozat, amíg a szakértő jóvá nem hagyja.

## Kapcsolódás

Tudományos folyóiratcikkhez a `q1-manuscript-discipline` és a kutatói workflow való, nem ez.
Irodalomkeresésnél a `prisma-irodalomkereses` adja a forrásokat, amelyek innen a forrástárba
kerülnek. A repó fejlesztéséhez a `spec-kit-sdd` folyamata használható
(`docs/kovetelmenyspecifikacio.md` ebben a szerkezetben készült).
