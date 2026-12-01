# Követelményspecifikáció: Expert Study Orchestra

**Állapot**: 1. változat | **Dátum**: 2026-12-01 | **Műfaj**: magas szintű szoftver-követelményspecifikáció

A dokumentum a `spec-kit-sdd` munkafolyamat spec-szerkezetét követi: felhasználói történetek
priorizálva, önállóan tesztelhetően; funkcionális követelmények `FR-xxx`; mérhető sikerkritériumok
`SC-xxx`. A „hogyan" a `docs/architektura.md`-ben van, ide nem tartozik.

## Felhasználói forgatókönyvek

### 1. történet – Megrendelt tanulmány összeállítása adatból (P1)

A szakértő kap egy megrendelést (például kamarai innovációs jelentés), van hozzá felmérési adata és
néhány kiindulási forrása, és negyedszáz oldalas, szerkeszthető Word-tanulmányt kell leadnia határidőre.

**Miért ez a legfontosabb**: ez a rendszer létezésének oka; a többi történet ennek a változata vagy
ellenőrzése.

**Önállóan tesztelhető**: egy valódi adatkészletből és három forrásból végigfuttatva a hat szakaszt,
a kimenet megnyitható Word-dokumentum, amelyben minden szám és hivatkozás visszakereshető.

**Elfogadási forgatókönyvek**

1. **Adott** egy felmérési adatfájl és egy megrendelői sablon, **amikor** a szakértő lefuttatja az
   első szakaszt, **akkor** gépileg olvasható tervet kap, amely megnevezi a fejezeteket, és
   fejezetenként felsorolja a szükséges adatokat és forrásokat.
2. **Adott** egy kész terv, **amikor** a forrásszakasz lefut, **akkor** minden tervezett hivatkozási
   igényhez vagy feloldott forrás tartozik azonosítóval, vagy `[ellenőrizendő]` jelölés – harmadik
   lehetőség nincs.
3. **Adott** egy kész szöveg, **amikor a** kiadási szakasz lefut, **akkor** a dokumentum tartalmazza a
   korlátok és a hatókör fejezetet, és a terjedelme a megrendelői korláton belül van.

### 2. történet – Számok és hivatkozások visszakövetése (P1)

A szakértő a leadás előtt (vagy egy bírálói kérdésre) meg akarja mutatni, hogy a 34. oldalon lévő szám
honnan jött.

**Miért ez a második**: a szakértői felelősség ezen áll; e nélkül a tanulmány nem védhető.

**Önállóan tesztelhető**: a kész anyagon lefuttatott ellenőrzés minden számhoz megadja az adattár
sorát, vagy jelzi, hogy nincs hozzá sor.

**Elfogadási forgatókönyvek**

1. **Adott** egy szöveg, amelyben szerepel egy szám, ami nincs az adattárban, **amikor** a
   szám-ellenőrzés lefut, **akkor** a találat megnevezi a fejezetet és a szám helyét.
2. **Adott** egy hivatkozás, amely nem szerepel a forrástárban, **amikor** az ellenőrzés lefut,
   **akkor** a kimenet elutasítja a hivatkozást, nem pedig kiegészíti.

### 3. történet – Jó gyakorlatok összegyűjtése és átvételi terve (P2)

A szakértő több helyszín vagy ország gyakorlatát hasonlítja össze, és átvételi javaslatot ír hozzá.

**Önállóan tesztelhető**: három gyakorlat összehasonlító táblája és egy átvételi terv előfeltételekkel.

**Elfogadási forgatókönyv**

1. **Adott** három leírt gyakorlat, **amikor** az összehasonlító szakasz lefut, **akkor** minden
   gyakorlathoz tartozik kontextus-feltétel, azaz annak kimondása, hogy mi kell az átvételéhez –
   az összehasonlítás nem áll meg a felsorolásnál.

### 4. történet – Szimulált bírálat leadás előtt (P2)

A szakértő tudni akarja, mit fog kérdezni a megrendelő vagy a bíráló, mielőtt leadja az anyagot.

**Önállóan tesztelhető**: a bírálói jelentés megnevezi a gyengeségeket és a kérdéseket, és minden
tételnél megadja a dokumentum helyét.

**Elfogadási forgatókönyv**

1. **Adott** egy kész szöveg, **amikor** a felülvizsgálati szakasz lefut három bírálói karakterrel,
   **akkor** a jelentés karakterenként külön válik, és a meta-összegzés rangsorolja a tételeket.

### Peremesetek

- Nincs elérhető adat egy tervezett fejezethez → a fejezet nem íródik meg találgatásból; a terv
  módosul, vagy a fejezet nyitott tételként marad.
- A megrendelő terjedelmi korlátja kisebb, mint a tervezett tartalom → a rövidítés a kiadási kapu
  szabályai szerint történik, és soha nem a korlátok vagy a hatókör fejezet terhére.
- Egy hivatkozás nem feloldható → `[ellenőrizendő]` marad a leadott anyagban is, ha a szakértő így
  dönt; a rendszer nem tünteti el.
- Ugyanaz a szám két fejezetben más értékkel szerepel → ütközésként jelenik meg, nem kerül feloldásra.
- A futás félbeszakad → a következő indulás a futás könyvtárából folytatja, nem kezdi újra.

## Funkcionális követelmények

- **FR-001**: A rendszer MUST gépileg olvasható tervet (`terv.json`) előállítani, amely fejezetenként
  megnevezi a tartalmat, a szükséges adatokat, a hivatkozási igényeket és a tervezett ábrákat.
- **FR-002**: A rendszer MUST zárt forrástárat (`forrastar.json`) vezetni: a szövegben csak olyan
  hivatkozás szerepelhet, amely a forrástárban azonosítóval szerepel.
- **FR-003**: A rendszer MUST minden, a szövegben szereplő számot az adattár (`adattar.json`) egy
  sorához kötni, amely megadja a szám forrását, mértékegységét és keletkezési idejét.
- **FR-004**: A rendszer MUST jelezni minden olyan számot és hivatkozást, amely nem kötható vissza,
  és MUST NOT a hiányt saját becsléssel pótolni.
- **FR-005**: A szakértő MUST tudni szakaszonként jóváhagyni vagy visszadobni a kimenetet, és a
  döntés a futás naplójába kerül.
- **FR-006**: A rendszer MUST változásnaplót (`valtozasnaplo.json`) írni minden felülvizsgálati
  körben: mit változtatott, melyik bírálói tételre, és mit hagyott szándékosan változatlanul.
- **FR-007**: A rendszer MUST a kész anyagot magyar nyelvű, szerkeszthető `.docx` formátumban
  előállítani, és MUST tudni PDF-et is készíteni belőle.
- **FR-008**: A rendszer MUST a megrendelői formai követelményeket (terjedelem, fejezetrend,
  arculat) külön, gépileg olvasható fájlból venni, és a kiadási kapunál ellenőrizni.
- **FR-009**: A rendszer MUST a kész anyagban kimondani a hatókört és a korlátokat, és a terjedelmi
  rövidítés MUST NOT ezek terhére történni.
- **FR-010**: A rendszer MUST a szakértő tacit területét érintetlenül hagyni: szakmai ítéletet,
  megrendelői szándékot és politikai mérlegelést javaslatként ad, döntésként nem.
- **FR-011**: A rendszer MUST a megválaszolhatatlan bírálói kérdést nyitott tételként megjeleníteni,
  és MUST NOT elhallgatni.
- **FR-012**: A rendszer MUST támogatni a félbeszakadt futás folytatását a futás könyvtárából.
- **FR-013**: A rendszer SHOULD a hat dokumentumtípushoz sablont adni, és MUST megengedni új sablon
  hozzáadását a meglévők módosítása nélkül.
- **FR-014**: A segédszkriptek MUST modellkulcs nélkül futni, és MUST hibakóddal jelezni a bukott
  ellenőrzést, hogy automatizálható legyen.

## Kulcsfogalmak

- **Futás**: egy megrendelés egy végigvitele; könyvtár, amely a terv, a forrástár, az adattár, a
  szöveg, a bírálatok és a kiadott dokumentum állapotát tartja.
- **Forrástár**: a futásban engedélyezett hivatkozások zárt készlete, azonosítóval és feloldási
  állapottal.
- **Adattár**: a futásban engedélyezett számok zárt készlete, forrással és mértékegységgel.
- **Kapu**: szakaszzáró ellenőrzés, ítélete ÁTENGED, JAVÍT vagy ELUTASÍT, bizonyítékkal.
- **Megrendelői profil**: a formai és tartalmi követelmények gépileg olvasható leírása.
- **Nyitott tétel**: olyan kérdés vagy hiány, amely a szakértő tudását, adatát vagy döntését igényli.

## Sikerkritériumok

- **SC-001**: Egy kész tanulmányban minden szám és minden hivatkozás egy lépésben visszakövethető a
  forrásáig; a nem visszakövethetők száma nulla, vagy mindegyik `[ellenőrizendő]` jelölést kapott.
- **SC-002**: A leadott anyag a megrendelői terjedelmi és fejezetrendi követelményeket teljesíti,
  utólagos kézi igazítás nélkül.
- **SC-003**: Egy megrendelés végigvitele a terv elfogadásától a kiadásig legfeljebb öt munkamenetet
  igényel, és a félbeszakadt futás folytatható adatvesztés nélkül.
- **SC-004**: A szimulált bírálat a leadás előtt megtalálja azoknak a kérdéseknek a többségét,
  amelyeket a megrendelő utóbb valóban feltesz (a szakértő futásonként visszajelzi, melyeket).
- **SC-005**: Az ellenőrző szkriptek egy közepes méretű futáson egy percen belül végeznek, és
  bukott ellenőrzés esetén nem nulla hibakódot adnak.
- **SC-006**: Új dokumentumtípus sablonja a meglévő fájlok módosítása nélkül hozzáadható.

## Feltevések

- A szakértő felel a tartalomért és a leadásért; a rendszer nem ad ki semmit az ő jóváhagyása nélkül.
- Az adat a szakértőtől jön, elemzett vagy nyers formában; a rendszer nem gyűjt adatot és nem számol
  helyette statisztikát.
- Az AI-munkamenet külső (Claude, ChatGPT vagy más); a repó promptokat, kapukat és szkripteket ad,
  nem modellt futtat.
- A kimenet elsődlegesen magyar; a kétnyelvű változat a sablonok dolga, nem a folyamatéi.
- A hivatkozások feloldása nyilvános azonosítókkal (DOI, Crossref, OpenAlex) történik; zárt
  adatbázisok licencfeltételei a szakértő felelőssége.
