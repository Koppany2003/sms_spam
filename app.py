"""Streamlit user interface for the SMS spam classifier."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import streamlit as st

from src.config import MODEL_DIR, REPORT_DIR
from src.model_training import train_and_evaluate

st.set_page_config(page_title="SMS Spam felismerő", page_icon="📩", layout="wide")


@st.cache_resource
def load_project_models():
    """Load saved pipelines; train them automatically on the first run."""
    required_files = [
        MODEL_DIR / "logistic_regression.joblib",
        MODEL_DIR / "decision_tree.joblib",
        REPORT_DIR / "metrics.json",
    ]
    if not all(path.exists() for path in required_files):
        train_and_evaluate()

    models = {
        "Logisztikus regresszió": joblib.load(MODEL_DIR / "logistic_regression.joblib"),
        "Döntési fa": joblib.load(MODEL_DIR / "decision_tree.joblib"),
    }
    with (REPORT_DIR / "metrics.json").open("r", encoding="utf-8") as file:
        metrics = json.load(file)
    return models, metrics


st.title("📩 Spam üzenetek felismerése")
st.write(
    "A program gépi tanulással becsüli meg, hogy egy SMS spam vagy normál üzenet. "
    "A két kipróbált modell: logisztikus regresszió és döntési fa."
)

try:
    with st.spinner("Modellek betöltése – első indításkor az adatállomány letöltése és a tanítás is megtörténik..."):
        models, project_metrics = load_project_models()
except Exception as error:
    st.error(f"Nem sikerült betölteni a modelleket: {error}")
    st.info("Ellenőrizd az internetkapcsolatot, majd indítsd újra az alkalmazást.")
    st.stop()

best_key = project_metrics["best_model"]
model_labels = {
    "logistic_regression": "Logisztikus regresszió",
    "decision_tree": "Döntési fa",
}
model_names = list(models.keys())
model_choice = st.sidebar.selectbox("Használt modell", model_names)

st.sidebar.caption(
    "Az adatbázis angol nyelvű SMS-eket tartalmaz, ezért a modell elsősorban angol üzenetekre használható."
)

left_column, right_column = st.columns([1.2, 0.8])
with left_column:
    st.subheader("Üzenet ellenőrzése")
    message = st.text_area(
        "Másold ide az SMS vagy e-mail szövegét:",
        height=160,
        placeholder="Példa: Congratulations! You have won a free prize...",
    )
    check_button = st.button("Üzenet ellenőrzése", type="primary", use_container_width=True)

    if check_button:
        if not message.strip():
            st.warning("Előbb írj be egy üzenetet.")
        else:
            selected_model = models[model_choice]
            prediction = selected_model.predict([message])[0]
            probabilities = selected_model.predict_proba([message])[0]
            classes = list(selected_model.classes_)
            spam_probability = float(probabilities[classes.index("spam")])

            if prediction == "spam":
                st.error("⚠️ A modell szerint ez az üzenet SPAM.")
            else:
                st.success("✅ A modell szerint ez az üzenet NEM SPAM.")

            st.metric("Spam valószínűségi becslés", f"{spam_probability * 100:.1f}%")
            st.caption(
                "A százalék a modell becslése, nem garantált bizonyosság. "
                "A téves besorolás lehetősége mindig fennáll."
            )

with right_column:
    st.subheader("A tanítás adatai")
    first_metric, second_metric = st.columns(2)
    first_metric.metric("Összes SMS", f"{project_metrics['dataset_rows']:,}".replace(",", " "))
    second_metric.metric("Spam üzenet", f"{project_metrics['spam_messages']:,}".replace(",", " "))
    st.write(f"Tanítóhalmaz: **{project_metrics['train_rows']}** üzenet")
    st.write(f"Validációs halmaz: **{project_metrics['validation_rows']}** üzenet")
    st.write(f"Végső teszthalmaz: **{project_metrics['test_rows']}** üzenet")
    st.write(f"Legjobb F1 modell: **{model_labels[best_key]}**")

st.divider()
st.subheader("Modellek összehasonlítása")
metric_columns = st.columns(4)
for column, metric_key, label in zip(
    metric_columns,
    ["accuracy", "precision", "recall", "f1_score"],
    ["Accuracy", "Precision (spam)", "Recall (spam)", "F1-score (spam)"],
):
    column.metric(label, f"{project_metrics['metrics'][best_key][metric_key] * 100:.1f}%")

chart_path = REPORT_DIR / "model_comparison.png"
if chart_path.exists():
    st.image(str(chart_path), caption="A két modell teljesítményének összehasonlítása")

with st.expander("Confusion matrix – logisztikus regresszió"):
    image_path = REPORT_DIR / "confusion_matrix_logistic_regression.png"
    if image_path.exists():
        st.image(str(image_path))
with st.expander("Confusion matrix – döntési fa"):
    image_path = REPORT_DIR / "confusion_matrix_decision_tree.png"
    if image_path.exists():
        st.image(str(image_path))