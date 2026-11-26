"""A gépi tanulási modellek tanításának és kiértékelésének parancssori indítása."""

from src.model_training import train_and_evaluate


MODELLNEVEK = {
    "logistic_regression": "Logisztikus regresszió",
    "decision_tree": "Döntési fa",
}
MEROSZAMNEVEK = {
    "accuracy": "Összesített pontosság",
    "precision": "Pozitív találatok pontossága",
    "recall": "Érzékenység",
    "f1_score": "F1-mérték",
}


def main() -> None:
    print("Az adatállomány betöltése és a modellek tanítása...\n")
    eredmenyek = train_and_evaluate()

    print(f"Az adatállomány mérete: {eredmenyek['dataset_rows']} SMS")
    print(
        "Az adatok felosztása: "
        f"tanító={eredmenyek['train_rows']}, "
        f"ellenőrző={eredmenyek['validation_rows']}, "
        f"végső tanításhoz felhasznált={eredmenyek['model_fit_rows']}, "
        f"teszt={eredmenyek['test_rows']}\n"
    )
    print("Eredmények a külön teszthalmazon (a kéretlen üzenetekre számolva):")

    for modellkulcs, meroszamok in eredmenyek["metrics"].items():
        print(f"\n{MODELLNEVEK.get(modellkulcs, modellkulcs)}")
        for meroszamkulcs, ertek in meroszamok.items():
            print(f"  {MEROSZAMNEVEK.get(meroszamkulcs, meroszamkulcs):38s}: {ertek:.4f}")

    legjobb = MODELLNEVEK.get(eredmenyek["best_model"], eredmenyek["best_model"])
    print(f"\nAz ellenőrző adatok alapján kiválasztott modell: {legjobb}")
    print("Az eredmények a reports/ mappába, a betanított modellek a models/ mappába kerültek.")


if __name__ == "__main__":
    main()
