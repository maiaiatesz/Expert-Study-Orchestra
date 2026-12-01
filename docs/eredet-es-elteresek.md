# Eredet és eltérések

A repó a Google Cloud AI Research **PaperOrchestra** keretrendszerének architektúráját ülteti át
(Song, Y., Song, Y., Pfister, T., & Yoon, J. (2026). PaperOrchestra: A Multi-Agent Framework for
Automated AI Research Paper Writing. *arXiv:2604.05018*; kód: `google-research/paper-orchestra`,
Apache-2.0). A forrásmű célja a tudományos cikkírás automatizálása gépi tanulási konferenciákra; ez
a repó ugyanazt a szerkezeti gondolatot szakértői és szakpolitikai anyagokra alkalmazza, emberi
döntési pontokkal.

## Átvett mechanizmusok

| PaperOrchestra | Itt | Miért működik a szakértői műfajban is |
|---|---|---|
| `outline.json`: gépileg olvasható terv a vázlatágenstől | `terv.json` fejezetenkénti adat- és forrásigénnyel | A terv ellenőrizhetővé teszi, hogy minden fejezetnek van fedezete, még a megírás előtt |
| `citation_map.json`: a szövegíró csak ezeket a kulcsokat használhatja | zárt `forrastar.json`, `[Fxxx]` jelöléssel | Szerkezetileg zárja ki a fabrikált hivatkozást |
| `experimental_log.md` mint a számok egyetlen igazsága | zárt `adattar.json`, `{Axxx}` jelöléssel | A szakértői anyagban minden értéknek visszakövethetőnek kell lennie |
| tudás-izolációs blokk minden író-promptban | `promptok/00-keret.md` | A modell nem emlékezetből állít jogszabályt, statisztikát vagy intézményi gyakorlatot |
| bírálói ágens konfigurálható karakterrel | három karakter: megrendelő, szakmai bíráló, kritikus olvasó | A leadás előtti bírálat annyit ér, amennyire kellemetlen |
| reflexiós kör korláttal és worklog-gal | legfeljebb három javítási kör, `valtozasnaplo.json` | A javítás így nem csúszik végtelen csiszolásba, és auditálható |
| formázási ágens a renderelt kimeneten | KIADÁS kapu és `terjedelem.py` | A megrendelői formai előírás a leadás feltétele, nem utólagos igazítás |
| anti-inflációs, szkeptikus rubrika pontszámokkal | `kapuk/rubrikak.md` ítélet-korlátokkal | A tengelyek hasznosak; a pontszám helyett kapu-ítélet illeszkedik a munkafolyamathoz |
| P0/P1 hivatkozás-priorizálás a citation-F1 mérőből | `prioritas` mező a forrástárban | A „must-have" forrásokon más a szigor, mint a háttéranyagon |
| célzott és feltáró keresési feladat a vázlatból | a `forrasigeny` kétrétegű bontása és a `feltett_hianyossag` sor | A szakértői érték azon áll, hol nem működik a meglévő gyakorlat |

## Szándékos eltérések

**Nincs automatikus végigfutás.** Az eredeti egy hívással kéziratot állít elő, és hiba esetén
háromszor újrapróbálja. Itt minden szakasz kapuval zárul, és a kapu a szakértő jóváhagyására vár.
A szakértői anyagért egy megnevezett ember felel, és a felelősség nem delegálható egy
`while` ciklusra.

**Nincs pontszám.** Az eredeti autoraterek 0–100 skálán és 1–10 fokozatokon ítélnek. Itt a kapuk
ÁTENGED / JAVÍT / ELUTASÍT ítéletet adnak bizonyítékkal, és a rubrikák ítélet-korlátokat
alkalmaznak a pontszám-sapkák helyett. Egy szakértői anyagnál a „76 pont" nem művelet: az kell
tudni, hogy leadható-e, és mi hiányzik hozzá.

**A korlátok kimondása kötelező.** Az eredeti tartalmi reflexiós promptja szó szerint azt írja elő,
hogy a szöveg soha ne mondjon ki korlátot (*„Never explicitly state a limitation"*). Ez a bíráló
modellnek tetsző szöveget állít elő, de a szakértői anyagban épp a hatókör és a korlát kimondása
védi meg a szakértőt. Itt ez a három rész — hatókör, korlátok, nyitott tételek — minden
dokumentumtípusban kötelező, és terjedelmi okból sem rövidíthető.

**A megválaszolhatatlan kérdés nem tűnik el.** Az eredeti azt mondja, hogy a hiányzó adatra
vonatkozó bírálói kérdést egyszerűen hagyja figyelmen kívül a javító ágens. Itt az ilyen kérdés
nyitott tételként bekerül a dokumentumba, és a szakértő dönt a sorsáról. A megrendelő számára az
is információ, hogy mit nem tudunk.

**Az adat nem a modelltől jön.** Az eredeti az `experimental_log.md`-ből táblázatot és elemzést
generál. Itt az adatágens nem számol: a szakértő elemzési kimenetét veszi fel, auditálja a
mértékegységet, az alapsokaságot és az időszakot, és az ütközéseket feloldás nélkül rögzíti.

**Nincs LaTeX és nincs anonimizálás.** A szakértői anyag szerkeszthető Word-dokumentumként megy a
megrendelőhöz, névvel és felelőssel. Az eredeti kettős vak bírálathoz anonimizál; itt a szerzőség
és az AI-használat megjelölése a tisztesség része.

## Licenc

Az eredeti Apache-2.0 alatt áll, ami a származtatott művet megengedi a licenc és a szerzői jogi
megjegyzés fenntartásával. Ez a repó nem tartalmazza az eredeti kódját: az architektúra és a
promptlogika átültetése saját megvalósítás, a `LICENSE` szerint ugyancsak Apache-2.0 alatt. Az
eredetre való hivatkozás a `README.md`-ben és ebben a fájlban szerepel.
