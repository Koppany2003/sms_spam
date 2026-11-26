Ebben a lépésben a korábban elkészült logisztikus regresszió mellé bekerült a döntési fa. Elkészült a tanítási és kiértékelési folyamat, valamint a böngészőből használható felület.


- `src/config.py` – bekerültek a modellekhez és az értékeléshez szükséges közös beállítások.
- `requirements.txt` – kiegészült a diagramokhoz, a modellmentéshez és a webes felülethez szükséges csomagokkal.
- `src/model_training.py` – betanítja és összehasonlítja a logisztikus regressziót és a döntési fát.
- `train.py` – parancssorból elindítja a tanítást és kiírja a mérési eredményeket.
- `app.py` – a Streamlit-felület, ahol SMS-t lehet beírni, modellt választani és megtekinteni a besorolást.
- `tests/test_models.py` – ellenőrzi, hogy mindkét modell betanítható és tud előrejelzést adni.

Az adatokat tanító-, ellenőrző- és teszthalmazra osztjuk. A modell kiválasztása az ellenőrző adatok alapján történik, a végső mérés pedig külön teszthalmazon. A program accuracy, precision, recall és F1-értékeket számol, valamint tévesztési mátrixokat és összehasonlító diagramot készít.

## Futtatás

A tanítás és az eredmények előállítása:

```powershell
python train.py
```

A webes felület indítása:

```powershell
python -m streamlit run app.py
```

A felület angol SMS-ekkel használható megbízhatóbban, mert az eredeti tanítóadat is angol nyelvű.
