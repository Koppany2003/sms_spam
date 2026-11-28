"""Külön Streamlit-oldal a modellmérési eredmények letöltéséhez."""

import json

import streamlit as st

from src.config import REPORT_DIR
from src.eredmeny_export import meroszamok_csv_adat
from src.model_training import train_and_evaluate

st.title("A modellek eredményeinek letöltése")
st.write(
    "Ezen az oldalon a két modell teszthalmazon mért eredményeit lehet "
    "CSV-fájlba menteni. A fájl táblázatkezelőben is megnyitható."
)

meroszam_fajl = REPORT_DIR / "metrics.json"
if not meroszam_fajl.exists():
    with st.spinner("A mérési eredmények előállítása..."):
        try:
            train_and_evaluate()
        except Exception as hiba:
            st.error(f"Nem sikerült előállítani az eredményeket: {hiba}")
            st.stop()

try:
    with meroszam_fajl.open("r", encoding="utf-8") as fajl:
        adatok = json.load(fajl)
except (OSError, json.JSONDecodeError) as hiba:
    st.error(f"Nem sikerült beolvasni a mérési eredményeket: {hiba}")
    st.stop()

meroszamok = adatok.get("metrics", {})
if not meroszamok:
    st.warning("Még nincsenek elérhető mérési eredmények. Futtasd a tanítást újra.")
    st.stop()

st.subheader("Tesztelési eredmények")
st.write(f"A kiértékeléshez használt üzenetek száma: **{adatok.get('test_rows', '–')}**")
st.download_button(
    label="Mérési eredmények letöltése CSV-fájlként",
    data=meroszamok_csv_adat(meroszamok),
    file_name="sms_spam_meresi_eredmenyek.csv",
    mime="text/csv",
)
st.caption("A CSV pontosvesszővel tagolt, magyar Excelben is megnyitható formátumú.")
