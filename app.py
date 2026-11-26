"""Magyar nyelvű Streamlit-felület az SMS-spamfelismerő alkalmazáshoz."""

from __future__ import annotations

import json

import joblib
import streamlit as st

from src.config import MODEL_DIR, REPORT_DIR
from src.model_training import train_and_evaluate

st.set_page_config(page_title="SMS-spamfelismerő", page_icon="📩", layout="wide")


@st.cache_resource
def modellek_betoltese():
    """Betölti a mentett modelleket; első indításkor szükség esetén tanít is."""
    szukseges_fajlok = [
        MODEL_DIR / "logistic_regression.joblib",
        MODEL_DIR / "decision_tree.joblib",
        REPORT_DIR / "metrics.json",
    ]
    if not all(utvonal.exists() for utvonal in szukseges_fajlok):
        train_and_evaluate()

    modellek = {
        "Logisztikus regresszió": joblib.load(
            MODEL_DIR / "logistic_regression.joblib"
        ),
        "Döntési fa": joblib.load(MODEL_DIR / "decision_tree.joblib"),
    }
    with (REPORT_DIR / "metrics.json").open("r", encoding="utf-8") as fajl:
        meroszamok = json.load(fajl)
    return modellek, meroszamok


st.title("📩 Kéretlen SMS-ek felismerése")
st.write(
    "Az alkalmazás gépi tanulással becsüli meg, hogy egy üzenet kéretlen (spam) "
    "vagy normál üzenet-e. Két modellt lehet kipróbálni: logisztikus regressziót "
    "és döntési fát."
)

try:
    with st.spinner(
        "A modellek betöltése folyamatban van. Első indításkor az adatállomány "
        "letöltése és a modellek tanítása is megtörténik..."
    ):
        modellek, projekt_meroszamok = modellek_betoltese()
except Exception as hiba:
    st.error(f"Nem sikerült betölteni a modelleket: {hiba}")
    st.info("Ellenőrizd az internetkapcsolatot és a telepített csomagokat, majd indítsd újra az alkalmazást.")
    st.stop()

modellkulcsok = {
    "Logisztikus regresszió": "logistic_regression",
    "Döntési fa": "decision_tree",
}

st.sidebar.header("Beállítások")
kivalasztott_modell_neve = st.sidebar.selectbox(
    "Használt gépi tanulási modell", list(modellek.keys())
)
kivalasztott_modell = modellek[kivalasztott_modell_neve]
kivalasztott_modell_kulcsa = modellkulcsok[kivalasztott_modell_neve]

st.sidebar.caption(
    "Az adatállomány angol nyelvű SMS-eket tartalmaz, ezért a modell elsősorban "
    "angol üzenetek osztályozására alkalmas."
)

bal_oszlop, jobb_oszlop = st.columns([1.2, 0.8])

with bal_oszlop:
    st.subheader("Üzenet vizsgálata")
    uzenet = st.text_area(
        "Másold ide az SMS vagy e-mail szövegét:",
        height=160,
        placeholder="Példa: Congratulations! You have won a free prize...",
    )
    ellenorzes_gomb = st.button(
        "Üzenet ellenőrzése", type="primary", use_container_width=True
    )

    if ellenorzes_gomb:
        if not uzenet.strip():
            st.warning("Először írj be egy üzenetet!")
        else:
            becsles = kivalasztott_modell.predict([uzenet])[0]
            valoszinusegek = kivalasztott_modell.predict_proba([uzenet])[0]
            kategoriak = list(kivalasztott_modell.classes_)
            spam_valoszinuseg = float(valoszinusegek[kategoriak.index("spam")])

            if becsles == "spam":
                st.error("⚠️ A kiválasztott modell szerint ez az üzenet KÉRETLEN (SPAM).")
            else:
                st.success("✅ A kiválasztott modell szerint ez az üzenet NEM SPAM.")

            st.metric("A spam besorolás becsült valószínűsége", f"{spam_valoszinuseg * 100:.1f}%")
            st.caption(
                "A százalék a modell becslését mutatja, nem garantált bizonyosságot. "
                "A hibás besorolás lehetősége mindig fennáll."
            )

with jobb_oszlop:
    st.subheader("A tanítóadatok összefoglalása")
    elso_meroszam, masodik_meroszam = st.columns(2)
    elso_meroszam.metric(
        "Összes üzenet", f"{projekt_meroszamok['dataset_rows']:,}".replace(",", " ")
    )
    masodik_meroszam.metric(
        "Kéretlen üzenet", f"{projekt_meroszamok['spam_messages']:,}".replace(",", " ")
    )
    st.write(f"Tanító adatok: **{projekt_meroszamok['train_rows']}** üzenet")
    st.write(f"Ellenőrző adatok: **{projekt_meroszamok['validation_rows']}** üzenet")
    st.write(f"Végső tesztadatok: **{projekt_meroszamok['test_rows']}** üzenet")
    legjobb_nev = {
        "logistic_regression": "Logisztikus regresszió",
        "decision_tree": "Döntési fa",
    }.get(projekt_meroszamok["best_model"], projekt_meroszamok["best_model"])
    st.write(f"Ellenőrző adatok alapján legjobb modell: **{legjobb_nev}**")

st.divider()
st.subheader(f"A kiválasztott modell teljesítménye: {kivalasztott_modell_neve}")
modell_meroszamai = projekt_meroszamok["metrics"][kivalasztott_modell_kulcsa]
meroszam_oszlopok = st.columns(4)
megjelenitendo_meroszamok = [
    ("accuracy", "Összesített pontosság"),
    ("precision", "Pozitív találatok pontossága"),
    ("recall", "Érzékenység"),
    ("f1_score", "F1-mérték"),
]
for oszlop, (kulcs, cimke) in zip(meroszam_oszlopok, megjelenitendo_meroszamok):
    oszlop.metric(cimke, f"{modell_meroszamai[kulcs] * 100:.1f}%")

abra_utvonala = REPORT_DIR / "model_comparison.png"
if abra_utvonala.exists():
    st.image(str(abra_utvonala), caption="A két gépi tanulási modell teljesítményének összehasonlítása")

with st.expander("Tévesztési mátrix – logisztikus regresszió"):
    abra_utvonala = REPORT_DIR / "confusion_matrix_logistic_regression.png"
    if abra_utvonala.exists():
        st.image(str(abra_utvonala))

with st.expander("Tévesztési mátrix – döntési fa"):
    abra_utvonala = REPORT_DIR / "confusion_matrix_decision_tree.png"
    if abra_utvonala.exists():
        st.image(str(abra_utvonala))

st.caption(
    "Fontos: ez egy oktatási célú bemutatóprogram. Ne alapozz kizárólag erre "
    "biztonsági vagy pénzügyi döntést, és ne tekintsd a modell eredményét tévedhetetlennek."
)
