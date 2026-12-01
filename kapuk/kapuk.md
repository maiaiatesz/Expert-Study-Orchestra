# Kapuk

Minden szakasz kapuval zárul. A kapu nem minősítés, hanem átengedési döntés: azt mondja meg, hogy
a következő szakasz indulhat-e ezzel az anyaggal.

## Az ítéletek

| Ítélet | Mit jelent | Mi következik |
|---|---|---|
| **ÁTENGED** | A szakasz kimenete teljesíti a kapu feltételeit | A szakértő jóváhagyásával a következő szakasz indul; az átengedett tétel innentől védett |
| **JAVÍT** | A kimenet megvan, de megnevezett hiányokkal | Ugyanez a szakasz fut újra, csak a megnevezett pontokon |
| **ELUTASÍT** | A kimenet nem alkalmas továbbvitelre | Nem a megfogalmazás csiszolása következik, hanem az előző szakasz felülvizsgálata |

Minden ítélet **bizonyítékot** idéz: a dokumentum helyét (fejezet, bekezdés) vagy a tár azonosítóját
(`F003`, `A012`, `FI-07`). Bizonyíték nélküli ítélet érvénytelen. Pontszám és számszerű bizonyossági
fok nincs; sorrend lehet.

## Átengedési szabályok

- **Védett örökség.** Amit egy kapu átengedett és a szakértő jóváhagyott, azt a későbbi szakaszok nem
  bírálják felül kérés nélkül. Az ellentmondást jelzik, és a szakértő dönt.
- **Két elutasítás.** Ha ugyanaz az anyag kétszer kap ELUTASÍT ítéletet, a munka visszakerül a
  tervszakaszba. A harmadik próbálkozás ugyanazon a szinten időt éget.
- **Zárt készletek.** A forrástár és az adattár lezárása után a szövegírás nem nyithatja meg őket.
  Új forrás vagy szám csak az adott szakasz újranyitásával kerül be, és ez a futás naplójába kerül.
- **Tudatos átugrás.** A szakértő átugorhat egy kaput; ekkor az átugrás ténye és indoka a futás
  naplójába kerül, és a kiadási jegyzőkönyvben megjelenik.

## A hat kapu feltételei

### TERV

ÁTENGED: minden fejezethez van adat- vagy forrásigény; a terjedelmek összege a korláton belül;
nincs árva alfejezet; minden adatigénynél kimondva a „ha nincs" ág.
ELUTASÍT: a megrendelés kérdése nem azonosítható, vagy a terv olyan állítást ígér, amelyhez
semmilyen elérhető adat nincs.

### FORRÁS

ÁTENGED: minden P0 forrás `feloldott`; minden forrásigényhez forrás vagy `nem_talalt` sor tartozik;
a felhasználási nyilvántartás kitöltött.
ELUTASÍT: a fő állítást egyetlen feloldott P0 forrás sem támasztja alá.

### ADAT

ÁTENGED: minden adatnak van mértékegysége, időszaka és forrása; az arányszámoknak alapsokasága;
minden adatigényhez adattári sor vagy kimondott hiány tartozik.
ELUTASÍT: olyan szám került be, amelynek forrása nem azonosítható.

### SZÖVEG

ÁTENGED: minden fejezet a tervezett állításra fut ki; minden hivatkozás `[Fxxx]`, minden szám
`{Axxx}`; nincs jelöletlen szám; a fejezetterjedelmek rendben.
ELUTASÍT: a két zárt készleten kívüli hivatkozás vagy szám jelent meg a szövegben.

### BÍRÁLAT

ÁTENGED: mindhárom karakter jelentése elkészült; a kritikus tételek javítva vagy nyitott tételként
megjelölve; a változásnapló minden kört dokumentál.
ELUTASÍT: a javítási kör elhallgatott egy hiányzó adatra irányuló kérdést, eltüntette a korlátokat,
vagy felerősítette az állítást a bírálat kezelése helyett.

### KIADÁS

ÁTENGED: nincs feloldatlan jelölés; a hivatkozások és a forrásjegyzék kölcsönösen fedik egymást;
a kötelező részek megvannak (vezetői összefoglaló, hatókör, korlátok, nyitott tételek, AI-használat);
a terjedelem a korláton belül.
ELUTASÍT: kötelező rész hiányzik, vagy a rövidítés a hatókör, a korlátok vagy a nyitott tételek
terhére történt.

## Ami egyik kapun sem múlik

A szakmai ítélet, a megrendelői szándék olvasata, a politikai mérlegelés és a leadás vállalása a
szakértőé. A kapu azt védi, hogy ezek a döntések tisztán, látható alternatívákkal és visszakövethető
anyagon szülessenek – nem azt dönti el, mi a helyes döntés.
