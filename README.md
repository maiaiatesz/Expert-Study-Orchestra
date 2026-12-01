# Expert Study Orchestra

Szakértői tanulmányok és szakpolitikai anyagok összeállításának munkafolyamata: ágens-promptok, kapuk,
értékelő rubrikák, dokumentumsablonok és segédszkriptek. A felépítés a Google Cloud AI Research
**PaperOrchestra** architektúráját (arXiv:2604.05018, Apache-2.0) ülteti át a szakértői műfajra, azzal a
különbséggel, hogy itt a szakértő dönt, nem a pipeline: minden szakasz emberi jóváhagyással zárul, és a
kimenet visszakövethető a forrásáig.

## Mire való

Megrendelt szakértői anyagok előállítására, ahol a felhasználó felel a tartalomért: kamarai és ágazati
helyzetelemzés, szakpolitikai javaslat, műszaki-szakértői auditjelentés, megvalósíthatósági tanulmány,
általános szakértői tanulmány, valamint jó gyakorlatok összegyűjtése és átvételi terve. A kész anyag
magyar nyelvű, szerkeszthető Word-dokumentum és PDF.

Nem erre való: lektorálatlan tömeggyártás, tudományos folyóiratcikk (arra a `q1-manuscript-discipline`
és a kutatói workflow van), és olyan anyag, amelynek adatai nincsenek meg.

## A hat szakasz

| Szakasz | Ágens | Kimenet | Kapu |
|---|---|---|---|
| 1. Terv | `promptok/01-vazlat-agens.md` | `terv.json`: szerkezet, adat- és forrásigény, ábraterv | TERV |
| 2. Forrás | `promptok/02-forras-agens.md` | `forrastar.json`, hivatkozásjegyzék | FORRÁS |
| 3. Adat | `promptok/03-adat-agens.md` | `adattar.json`: minden szám a forrásával | ADAT |
| 4. Szövegírás | `promptok/04-szakaszito-agens.md` | fejezetek a sablon szerint | SZÖVEG |
| 5. Felülvizsgálat | `promptok/05-felulvizsgalo-agens.md` | bírálói jelentés + javított változat | BÍRÁLAT |
| 6. Kiadás | `promptok/06-kiadas-agens.md` | docx és PDF, változásnapló | KIADÁS |

A kapuk ítéletei és a hozzájuk tartozó bizonyítékkövetelmények: `kapuk/kapuk.md`.
A hat szakasz együtt egy **futás**; a futás állapotát a `futas/<azonosito>/` könyvtár tartja.

## Gyors indulás

```bash
pip install -r requirements.txt           # python-docx, requests
cp -r sablonok/_vaz futas/2026-12-mkik    # új futás a vázból
```

Ezután a `promptok/` szakaszait egyenként futtatod a saját AI-munkamenetedben (Claude, ChatGPT,
bármi), a kimenetet a futás könyvtárába mented, és a szakasz végén a kapu ítéletét te hagyod jóvá.
A mechanikus ellenőrzéseket a `scripts/` végzi:

```bash
python scripts/forras_ellenorzo.py futas/2026-12-mkik/forrastar.json
python scripts/szam_konzisztencia.py futas/2026-12-mkik/
python scripts/terjedelem.py futas/2026-12-mkik/tanulmany.md --limit 25
python scripts/docx_epito.py futas/2026-12-mkik/tanulmany.md -o futas/2026-12-mkik/tanulmany.docx
```

Claude-munkamenetben a `skill/SKILL.md` ugyanezt a folyamatot vezeti végig.

## Mit vettünk át, és mit nem

Átvett mechanizmusok: a terv mint gépileg ellenőrizhető JSON; a **zárt forrástár** (csak az abban
szereplő hivatkozás használható, így fabrikált forrás nem kerülhet a szövegbe); a számok kötelező
visszakötése az adattárhoz; a korlátos reflexiós kör változásnaplóval; a renderelt kimenet formai
kapuja; a tudás-izolációs szabály (a modell csak az átadott anyagból dolgozhat, nem az emlékezetéből);
a szkeptikus, anti-inflációs értékelő rubrika; és a bírálói karakterek szimulációja.

Szándékosan **nem** vettük át az eredeti két utasítását, amely a benchmark pontszámát javítja, a
szakértői tisztességet viszont rontja: a hiányzó adatra vonatkozó bírálói kérdés figyelmen kívül
hagyását, és azt, hogy a szöveg soha ne mondjon ki korlátot. Itt a korlátok kimondása kötelező
(`kapuk/kapuk.md`, KIADÁS kapu), a megválaszolhatatlan kérdés pedig nyitott tételként jelenik meg.

## Dokumentáció

- `docs/kovetelmenyspecifikacio.md` – magas szintű szoftver-követelményspecifikáció
- `docs/architektura.md` – a futás adatmodellje és a fájlok szerződései
- `docs/eredet-es-elteresek.md` – mi jön a PaperOrchestrából, mi a sajátunk, és miért
- `kapuk/rubrikak.md` – értékelő rubrikák (forrásminőség, érvelés, használhatóság)

## Licenc és eredet

Saját kód és promptanyag: lásd `LICENSE` (Apache-2.0, az eredeti feltételeivel összhangban).
Az eredeti: [google-research/paper-orchestra](https://github.com/google-research/paper-orchestra),
Apache-2.0, © 2026 Google LLC. Hivatkozás: Song, Y., Song, Y., Pfister, T., & Yoon, J. (2026).
PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing. *arXiv:2604.05018*.
