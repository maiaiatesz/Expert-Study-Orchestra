"""Közös segédfüggvények az ellenőrző szkriptekhez. Csak stdlib."""
import json
import re
import sys
from pathlib import Path

FORRAS_JELOLES = re.compile(r"\[F(\d{3,4})\]")
ADAT_JELOLES = re.compile(r"\{A(\d{3,4})\}")
NYITOTT_JELOLES = re.compile(r"\[NYITOTT:([^\]]*)\]")
# Szerkezeti számok, amelyeket nem kell adattári jelöléssel ellátni:
# fejezet- és listaszámok, évszámok, oldal- és szakaszhivatkozások, azonosítók.
SZERKEZETI = re.compile(
    r"(?:^|\s)(?:\d{1,2}\.(?:\d{1,2}\.?)*)(?=\s|$)"      # 3. / 4.2. fejezetszám
    r"|\b(?:19|20)\d{2}(?:[-–/](?:19|20)?\d{2})?\b"        # évszám, évszámpár
    r"|\b[A-ZÁÉÍÓÖŐÚÜŰ]{1,3}-\d{1,4}\b"                    # F001, AI-01, K-12
    r"|\b\d+\.\s"                                          # számozott lista
)
SZAM = re.compile(r"(?<![\w.,/-])(\d+(?:[.,]\d+)?)(?![\w./-])")


def betolt(utvonal, mi):
    p = Path(utvonal)
    if not p.exists():
        hiba(f"nincs ilyen fájl: {p} ({mi})")
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        hiba(f"{p} nem olvasható JSON: {e}")


def szoveg(utvonal):
    p = Path(utvonal)
    if not p.exists():
        hiba(f"nincs ilyen fájl: {p}")
    return p.read_text(encoding="utf-8")


def hiba(uzenet):
    print(f"HIBA: {uzenet}", file=sys.stderr)
    sys.exit(2)


class Jelentes:
    """Találatokat gyűjt, és kapu-ítéletet ad: ÁTENGED / JAVÍT / ELUTASÍT."""

    def __init__(self, kapu):
        self.kapu = kapu
        self.elutasit = []
        self.javit = []
        self.megjegyzes = []

    def E(self, hol, mi):
        self.elutasit.append((hol, mi))

    def J(self, hol, mi):
        self.javit.append((hol, mi))

    def M(self, mi):
        self.megjegyzes.append(mi)

    @property
    def itelet(self):
        if self.elutasit:
            return "ELUTASÍT"
        if self.javit:
            return "JAVÍT"
        return "ÁTENGED"

    def kiir(self):
        szelesseg = 78
        print("=" * szelesseg)
        print(f"{self.kapu} kapu")
        print("=" * szelesseg)
        for cimke, tetelek in (("ELUTASÍT", self.elutasit), ("JAVÍT", self.javit)):
            for hol, mi in tetelek:
                print(f"  [{cimke}] {hol}: {mi}")
        for mi in self.megjegyzes:
            print(f"  [megjegyzés] {mi}")
        if not (self.elutasit or self.javit):
            print("  nincs kifogás")
        print("-" * szelesseg)
        print(f"ítélet: {self.itelet}")
        return 0 if self.itelet == "ÁTENGED" else 1
