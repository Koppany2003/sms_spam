"""Ellenőrzések a mérési eredmények CSV-exportjához."""

import csv
import io
import unittest

from src.eredmeny_export import meroszamok_csv_adat


class EredmenyExportTeszt(unittest.TestCase):
    def test_magyar_fejlecet_es_modelleket_tartalmaz(self):
        eredmenyek = {
            "logistic_regression": {
                "accuracy": 0.95, "precision": 0.90, "recall": 0.80, "f1_score": 0.85
            },
            "decision_tree": {
                "accuracy": 0.88, "precision": 0.75, "recall": 0.70, "f1_score": 0.72
            },
        }
        adat = meroszamok_csv_adat(eredmenyek)
        szoveg = adat.decode("utf-8-sig")
        sorok = list(csv.reader(io.StringIO(szoveg), delimiter=";"))

        self.assertEqual(len(sorok), 3)
        self.assertEqual(sorok[0][0], "Modell")
        self.assertEqual(sorok[1][0], "Logisztikus regresszió")
        self.assertEqual(sorok[2][0], "Döntési fa")
        self.assertEqual(sorok[1][1], "95,00%")
        self.assertEqual(len(sorok[0]), 5)


if __name__ == "__main__":
    unittest.main()
