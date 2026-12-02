# Mesterséges intelligencia használatának dokumentációja

A projekt felépítését, az adatbetöltő és tanító modulokat, a gépi tanulási modellek kiértékelését, valamint a Streamlit webes felületet mi készítettük el. Generatív MI-t kizárólag néhány kisebb technikai és szintaktikai részfeladat pontosításához vettünk igénybe.

---

## 1. részfeladat: Magyar nyelvű tanítópéldák generálása (`magyar_nyelv.py`)

* **Használt MI-eszköz:** OpenAI ChatGPT / Google Gemini
* **Feladat:** Az eredeti UCI SMS Spam Collection adatbázis csak angol nyelvű üzeneteket tartalmazott, ezért szeretnénk kiegészíteni változatos magyar nyelvű spam és normál SMS-mintákkal úgy, hogy a `data_loader.py` duplikátumszűrője ne törölje ki őket.
* **Fontosabb prompt:** *„Írj Python szkriptet, amely sablonok és véletlenszerűen variált adatok (összegek, linkek, időpontok) segítségével 600 egyedi magyar spam és ham üzenetet fűz hozzá tabulátorral elválasztva az SMSSpamCollection fájlhoz.”*
* **Kapott eredmény:** Egy `random` modult és `set` adatszerkezetet használó adatgeneráló szkript.
* **Módosítás és ellenőrzés:** Lefuttattuk a szkriptet, újratanítottuk a modelleket a `train.py` segítségével, majd a webes felületen élő magyar nyelvű üzenetekkel ellenőriztük, hogy a besorolás pontosan működik-e.

---

## 2. részfeladat: Tévesztési mátrixok és összehasonlító ábra készítése (`src/model_training.py`)

* **Használt MI-eszköz:** OpenAI ChatGPT
* **Feladat:** A Logisztikus regresszió és a Döntési fa modell teszthalmazon elért eredményeit (Precision, Recall, F1-score, Accuracy) egyetlen áttekinthető oszlopdiagramon szerettük volna ábrázolni.
* **Fontosabb prompt:** *„Hogyan lehet matplotlib segítségével két osztályozó modell négy különböző metrikáját csoportosított oszlopdiagramon ábrázolni úgy, hogy az oszlopok tetején az értékek is megjelenjenek?”*
* **Kapott eredmény:** Egy `plt.subplots` és `axis.bar_label` alapú ábrázolási függvény.
* **Módosítás és ellenőrzés:** Beépítettük a `_save_model_comparison` függvénybe, magyar nyelvű feliratokkal láttuk el, és összevetettük a kirajzolt értékeket a `reports/metrics.json` fájl adataival.

---

## 3. részfeladat: Egységtesztek és virtuális környezet hibakeresése (`tests/`)

* **Használt MI-eszköz:** OpenAI ChatGPT
* **Feladat:** Offline egységtesztek írása az adatbetöltő és a modell-pipeline ellenőrzésére, valamint a PowerShell `streamlit` indítási hiba elhárítása.
* **Fontosabb prompt:** *„Hogyan írjak Python `unittest` tesztet ideiglenes fájlokkal (`tempfile`) egy tabulátorral tagolt TSV adatbetöltő függvény ellenőrzésére?”*
* **Kapott eredmény:** Példa a `tempfile.TemporaryDirectory()` használatára és a `python -m streamlit run app.py` indítási parancsra.
* **Módosítás és ellenőrzés:** Megírtuk a `tests/test_data_loader.py` és `tests/test_models.py` teszteket, majd `python -m unittest` paranccsal lefuttattuk és ellenőriztük őket.

---

## Összegző ellenőrzés
A projekt minden fájlját mindkét csapattag átnézte, helyi környezetben futtatta és tesztelte, így a teljes rendszer felépítését és működését mindketten ismerjük.
