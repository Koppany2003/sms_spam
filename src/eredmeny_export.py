"""A modellek mérési eredményeinek letölthető CSV-változata."""

import csv
import io

MODELLNEVEK = {
    "logistic_regression": "Logisztikus regresszió",
    "decision_tree": "Döntési fa",
}

MEROSZAMOK = [
    ("accuracy", "Összesített pontosság"),
    ("precision", "Pozitív találatok pontossága"),
    ("recall", "Érzékenység"),
    ("f1_score", "F1-mérték"),
]


def meroszamok_csv_adat(eredmenyek: dict) -> bytes:
    """A kiértékelési eredményeket magyar oszlopnevekkel CSV-vé alakítja.

    A pontosvessző az elválasztó, a számoknál vessző a tizedesjel, és UTF-8
    BOM kerül a fájl elejére, hogy magyar Excelben is jól jelenjenek meg az ékezetek.
    """
    kimenet = io.StringIO(newline="")
    iro = csv.writer(kimenet, delimiter=";")
    iro.writerow(["Modell", *(nev for _, nev in MEROSZAMOK)])

    for modellkulcs, meroszamok in eredmenyek.items():
        sor = [MODELLNEVEK.get(modellkulcs, modellkulcs)]
        for kulcs, _ in MEROSZAMOK:
            ertek = float(meroszamok.get(kulcs, 0.0)) * 100
            sor.append(f"{ertek:.2f}%".replace(".", ","))
        iro.writerow(sor)

    return ("\ufeff" + kimenet.getvalue()).encode("utf-8")
