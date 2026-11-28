# 5. fázis – Eredmények letöltése és dokumentáció

Az utolsó fejlesztési lépésben az alkalmazás kiegészült azzal, hogy a mérési eredményeket CSV-fájlként is le lehessen tölteni. Emellett elkészült a teljes projekt rövid leírása és a beadandóhoz szükséges dokumentáció.

## Most felkerült fájlok

- `src/eredmeny_export.py` – a modellek mérési eredményeit magyar oszlopnevekkel CSV-fájlba alakítja.
- `pages/1_eredmenyek_letoltese.py` – külön Streamlit-oldal az eredmények letöltéséhez.
- `tests/test_eredmeny_export.py` – ellenőrzi a CSV fejlécét, a modellneveket és a százalékos formátumot.
- `README.md` – röviden bemutatja a teljes projektet és a futtatást.
- `MI_HASZNALAT.md` – a generatív MI használatának dokumentálása.
- `PROJEKTTERV.md` – a két hallgató feladatainak és a tényleges munkának a nyilvántartása.
- `ADATFORRAS_ES_LICENC.md` és `ADATFORRAS_HIVATKOZAS.txt` – az adatállomány forrása és felhasználási feltételei.
- `GITHUB_MUNKAFOLYAMAT.md` – a közös GitHub-munkához készült útmutató.

A CSV pontosvesszővel tagolt, és UTF-8 BOM-mal készül, hogy a magyar ékezetek táblázatkezelőben is megfelelően jelenjenek meg.

## Ellenőrzés

```powershell
python -m unittest discover -s tests -v
```

A teljes alkalmazás indítása:

```powershell
python -m streamlit run app.py
```

A Streamlit oldalsávjában megjelenik az eredmények letöltésére szolgáló oldal is. A projektterv és az MI-használati leírás kitöltendő részeit a tényleges közös munka alapján egészítsétek ki.
