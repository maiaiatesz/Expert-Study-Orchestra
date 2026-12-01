# Sablon: műszaki-szakértői auditjelentés

**Mire**: megfelelőségi vizsgálat, hardver-, szoftver- vagy folyamataudit, dokumentáció-bírálat.
Jellemző terjedelem 15–40 oldal, a követelmények számától függően.

## Fejezetrend

1. **Az audit tárgya és megbízása** – mit vizsgáltunk, kinek a megbízásából, mely dokumentumok és
   rendszerek alapján, milyen időpontban.
2. **Követelményalap** – a mérce: jogszabály, norma, szerződéses előírás, műszaki specifikáció.
   Tételesen, azonosítóval, `[Fxxx]` hivatkozással.
3. **Módszer** – mit tekintettünk bizonyítéknak (dokumentum, mérés, bejárás, interjú, kódolvasás),
   és mi volt a hozzáférés korlátja.
4. **Követelmény-mátrix** – követelményenként: azonosító, mérce, megállapítás, bizonyíték helye,
   ítélet (megfelel / részben megfelel / nem felel meg / nem vizsgálható), súlyosság.
5. **Találatok részletesen** – súlyosság szerint rendezve. Találatonként: mit láttunk, mihez
   mérten, mi a következménye, mi a javasolt intézkedés.
6. **Összegző ítélet** – a mátrix alapján, kimondva, mi az, amit az audit nem fedett le.
7. **Intézkedési javaslatok** – prioritással, felelőssel, ellenőrzési ponttal.
8. **Hatókör és korlátok**, **Nyitott tételek**, **Források**, **Függelék** (naplók, kivonatok)

## Műfaji szabályok

Az ítélet mindig a mérce megnevezésével érvényes: „nem felel meg" önmagában nem állítás, „a 4.2.1
pont szerinti naplózási követelményt nem teljesíti, a bizonyíték a konfigurációs kivonat 12. sora"
igen. Mérce nélküli szakmai rosszallás külön fejezetbe tartozik, és nem auditmegállapítás.

A **nem vizsgálható** ítélet önálló kategória, és nem olvad bele a megfeleléssel. Ahol a
hozzáférés, a dokumentáció vagy az idő hiánya miatt nem lehetett megállapítást tenni, ott ez az
ítélet szerepel, a hiány okával együtt. Ez védi a szakértőt és tájékoztatja a megrendelőt.

A súlyosság skálája a jelentés elején definiált, és végig ugyanaz. A javaslat nem szigorúbb és nem
engedékenyebb, mint a találat súlyossága.
