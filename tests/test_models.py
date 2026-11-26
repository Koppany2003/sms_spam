"""Hálózati kapcsolat nélkül futtatható ellenőrzések a gépi tanulási modellekhez."""

import unittest

from src.model_training import create_models


class ModellMukodesTeszt(unittest.TestCase):
    def setUp(self):
        self.uzenetek = (
            [
                "hello how are you today",
                "are we meeting after class",
                "please call me when you arrive",
                "thanks for your help yesterday",
                "the lecture starts at nine",
                "i will be home soon",
                "can you send the homework",
                "see you tomorrow morning",
                "what time is the train",
                "happy birthday have a nice day",
                "your package has arrived safely",
                "dinner is ready at home",
            ]
            * 2
            + [
                "win a free prize now click here",
                "claim your cash reward today",
                "urgent you won a free vacation",
                "congratulations claim your prize",
                "free entry in our mobile contest",
                "limited offer call now to win",
                "claim your bonus cash immediately",
                "you have won a brand new phone",
                "exclusive offer text winner now",
                "get free credit by calling now",
                "urgent claim your reward today",
                "winner selected receive free gift",
            ]
            * 2
        )
        self.cimkek = ["ham"] * 24 + ["spam"] * 24

    def test_mindket_modell_tanit_es_besorol(self):
        for modell_nev, modell in create_models().items():
            with self.subTest(modell=modell_nev):
                modell.fit(self.uzenetek, self.cimkek)
                becslesek = modell.predict(
                    ["please call me tomorrow", "claim your free prize now"]
                )
                self.assertEqual(len(becslesek), 2)
                self.assertTrue(set(becslesek).issubset({"ham", "spam"}))
                self.assertEqual(modell.classes_.tolist(), ["ham", "spam"])


if __name__ == "__main__":
    unittest.main()
