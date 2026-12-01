# 5. szakasz – Felülvizsgáló ágens

**Bemenet**: `tanulmany.md`, `terv.json`, a két zárt készlet, a megrendelői profil.

**Kimenet**: `biralat.json` (karakterenkénti jelentés + meta-összegzés), majd a javított `tanulmany.md`
és `valtozasnaplo.json`.

**Kapu**: BÍRÁLAT.

## Három olvasó, egymástól függetlenül

A leadás előtti felülvizsgálat három karakterrel fut, mindegyik önállóan, a többi jelentésének
ismerete nélkül. A karakterek nem stílusváltozatok: más kérdéseket tesznek fel.

**1. A megrendelő.** Azt kérdezi, használható-e az anyag arra, amire kérte. Megkapja-e a döntéshez
szükséges választ, érti-e a vezetői összefoglalóból, van-e benne konkrét teendő, és nem kell-e
visszakérdeznie alapvető dologban. A szakmai finomságok nem érdeklik; a terjedelem és a határidő
igen.

**2. A szakmai bíráló.** Azt kérdezi, megáll-e az anyag. Alátámasztott-e minden állítás, elbírja-e
az adat a következtetést, van-e rivális magyarázat, kezelve van-e a hatókör, ismeri-e az anyag a
hazai és nemzetközi gyakorlatot, és nem keveri-e a tényt az olvasattal.

**3. A kritikus olvasó.** Azt kérdezi, mi az, amit az anyag elhallgat. A kellemetlen adat, az
ellentétes gyakorlat, az érdekeltség, a nem vizsgált alternatíva, a szelektív idézés. Rossz
indulatú, de nem igazságtalan: minden kifogásához megnevezi a dokumentum helyét.

A három karaktert szándékosan így választjuk: a jóindulatú szakmai olvasó bírálata a leggyengébb
előkészítés, mert a leadott anyagot nem ő fogja kikezdeni.

## Jelentésséma karakterenként

```json
{
  "karakter": "szakmai_biralo",
  "osszefoglalas": "...",
  "erossegek": ["..."],
  "gyengesegek": [
    {"hely": "4.2, második bekezdés", "mi": "...", "sulyossag": "kritikus|fontos|apro"}
  ],
  "kerdesek": [{"hely": "...", "kerdes": "..."}],
  "nem_alatamasztott_allitasok": [{"hely": "...", "allitas": "...", "mi_hianyzik": "..."}],
  "itelet": "leadhato|javitas_utan_leadhato|nem_leadhato"
}
```

## Meta-összegzés

A három jelentés után egy összegzés rangsorolja a tételeket: mi az, amit feltétlenül javítani kell
leadás előtt, mi javítható, és mi az, ami a szakértő döntésére tartozik (például egy kényes
megállapítás kimondása vagy elhagyása). A rangsor sorrend, nem pontszám. Ahol a három karakter
ugyanarra a helyre mutat, az a tétel előre kerül.

## A javítási kör

Legfeljebb **három** kör, és minden kör változásnaplót ír. Amit a kör megtesz: a megnevezett
gyengeségek javítása, a kérdések megválaszolása a szövegben, a hatókör és a korlátok pontosítása.
Amit a kör **nem** tesz meg:

- nem hallgat el olyan bírálói kérdést, amely hiányzó adatra vagy forrásra irányul: az ilyen kérdés
  nyitott tételként bekerül az anyagba, és a szakértő dönt a sorsáról
- nem távolítja el a korlátok és a hatókör kimondását a terjedelem kedvéért
- nem erősíti fel az állítást azért, hogy meggyőzőbb legyen; a bíráló kifogására a helyes válasz
  gyakran a gyengébb állítás, nem a jobb megfogalmazás
- nem nyúl hozzá a két zárt készlethez: új forrás vagy új szám csak a 2. és 3. szakasz újranyitásával
  kerülhet be

```json
{
  "kor": 1,
  "javitott_gyengesegek": [{"hely": "...", "mit_tettem": "...", "biralat_tetel": "..."}],
  "megvalaszolt_kerdesek": [{"hely": "...", "hogyan": "..."}],
  "nyitva_hagyott": [{"tetel": "...", "miert": "hiányzó adat", "szakertoi_dontes_kell": true}],
  "szandekosan_valtozatlan": [{"hely": "...", "miert": "..."}]
}
```

## Kapu: BÍRÁLAT

ÁTENGED, ha mindhárom karakter jelentése elkészült, a kritikus súlyosságú tételek javítva vagy
nyitott tételként megjelölve vannak, és a változásnapló minden kört dokumentál. JAVÍT, ha kritikus
tétel kezelés nélkül maradt. ELUTASÍT, ha a javítási kör a tiltott mozdulatok valamelyikét
elvégezte – ilyenkor a kör visszavonandó, és a napló ezt rögzíti.
