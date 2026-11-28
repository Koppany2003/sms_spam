# \# A mesterséges intelligencia használata

# 

# A projekt felépítését, az adathalmaz összeállítását, a gépi tanulási modellek kiválasztását és kiértékelését, valamint a Streamlit webes felület megtervezését és fő logikáját mi készítettük el. A fejlesztés során az \*\*OpenAI ChatGPT\*\*-t kiegészítő segédeszközként használtuk néhány konkrét technikai részprobléma megoldásához, szintaktikai kérdések tisztázásához és hibakereséshez.

# 

# \## Használt MI-eszköz

# \* \*\*OpenAI ChatGPT\*\*

# \---

# 

# \## Konkrét részfeladatok, használt promptok és ellenőrzés

# 

# \### 1. Szövegtisztító reguláris kifejezések (Regex) pontosítása (`src/preprocessing.py`)

# \* \*\*Feladat:\*\* A saját szövegelőfeldolgozó modulunkban egységes tokenekre szerettük volna cserélni az URL-eket és a különböző formátumú pénzösszegeket, de a kezdeti mintánk nem kezelte jól a magyar ezres elválasztó pontokat (pl. `150.000 Ft`).

# \* \*\*Példa prompt:\*\* \*„Hogyan tudok Python `re` modullal olyan reguláris kifejezést írni, amely egyszerre ismeri fel a magyar (pl. 150.000 Ft) és angol ($250) pénzösszegeket?”\*

# \* \*\*Kapott eredmény:\*\* Egy általános reguláris kifejezés pénznemek és számformátumok illesztésére.

# \* \*\*Módosítás és ellenőrzés:\*\* A kapott mintát beillesztettük a saját `clean\_text()` függvényünkbe, kiegészítettük a `token\_money` és `token\_url` cserékkel, majd a `tests/test\_pipeline.py` egységtesztjeivel ellenőriztük, hogy magyar és angol mondatokon is hibátlanul működik-e.

# 

# \### 2. Tévesztési mátrixok (Confusion Matrix) együttes ábrázolása (`src/train.py`)

# \* \*\*Feladat:\*\* A három betanított modellünk eredményeit egyetlen áttekinthető ábrán, egymás mellett szerettük volna megjeleníteni a dokumentációhoz.

# \* \*\*Példa prompt:\*\* \*„Hogyan lehet matplotlib és seaborn segítségével három modell confusion matrixát egyetlen ábrán, egymás mellett megjeleníteni?”\*

# \* \*\*Kapott eredmény:\*\* Egy `plt.subplots(1, 3)` alapú ábrázolási vázlat `sns.heatmap` használatával.

# \* \*\*Módosítás és ellenőrzés:\*\* A kódrészletet összekötöttük a saját kiértékelő ciklusunkkal, magyar nyelvű tengelyfeliratokat és címeket adtunk hozzá, valamint manuálisan összevetettük a kirajzolt cellák értékeit a `classification\_report` kimenetével.

# 

# \### 3. Streamlit állapotkezelés (`st.session\_state`) példagombokhoz (`app.py`)

# \* \*\*Feladat:\*\* A saját készítésű webes felületünkön gyors tesztgombokat akartunk elhelyezni, amelyek gombnyomásra beillesztenek egy-egy mintaüzenetet a szövegdobozba.

# \* \*\*Példa prompt:\*\* \*„Hogyan tudok Streamlitben gombnyomásra előre megírt példaszöveget betölteni egy `st.text\_area` mezőbe?”\*

# \* \*\*Kapott eredmény:\*\* Rövid példa a `st.session\_state` használatára.

# \* \*\*Módosítás és ellenőrzés:\*\* A megoldást beépítettük a saját 3 füles elrendezésünkbe, hozzáadtuk a 4 magyar és angol példát, majd minden fület és a tömeges CSV-feltöltést is végigteszteltük böngészőben.

# 

# \### 4. Csomagtelepítési hibaüzenet értelmezése

# \* \*\*Feladat:\*\* A virtuális környezet beállításakor felmerülő csomagverzió-ütközés és elérési út hiba megoldása.

# \* \*\*Példa prompt:\*\* \*„Mit jelent a Python virtuális környezetben kapott ModuleNotFoundError telepítés után, és hogyan rögzítsem a verziókat a requirements.txt fájlban?”\*

# \* \*\*Kapott eredmény:\*\* Magyarázat a virtuális környezet aktiválására és a minimális verziószámok (`>=`) megadására.

# \* \*\*Módosítás és ellenőrzés:\*\* Mindkét csapattag gépén tiszta `.venv` környezetben telepítettük a csomagokat, és lefuttattuk a teljes munkafolyamatot (`generate\_dataset.py` → `eda.py` → `train.py` → `unittest`), igazolva a projekt reprodukálhatóságát.

# 

# \---

