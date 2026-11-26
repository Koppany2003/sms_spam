"""Két szövegosztályozó gépi tanulási modell tanítása és kiértékelése."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

from src.elso_modell import logisztikus_modell_letrehozasa, szoveg_pipeline

from src.config import (
    LABELS,
    MODEL_DIR,
    RANDOM_STATE,
    REPORT_DIR,
    TEST_SIZE,
)
from src.data_loader import load_dataset


def create_models() -> dict[str, Pipeline]:
    """Létrehozza a két összehasonlítandó szövegosztályozó modellt."""
    return {
        # Az első fázisban elkészített logisztikus regressziót használjuk tovább.
        "logistic_regression": logisztikus_modell_letrehozasa(),
        # A második modell ugyanazt a TF-IDF feldolgozást kapja, de döntési fát használ.
        "decision_tree": szoveg_pipeline(
            DecisionTreeClassifier(
                max_depth=30,
                min_samples_leaf=2,
                class_weight="balanced",
                random_state=RANDOM_STATE,
            )
        ),
    }


def _calculate_metrics(y_true: pd.Series, y_pred: Any) -> dict[str, float]:
    """Kiszámítja a spam kategória szokásos osztályozási mérőszámait."""
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision": float(precision_score(y_true, y_pred, pos_label="spam", zero_division=0)),
        "recall": float(recall_score(y_true, y_pred, pos_label="spam", zero_division=0)),
        "f1_score": float(f1_score(y_true, y_pred, pos_label="spam", zero_division=0)),
    }


def _save_confusion_matrix(y_true: pd.Series, y_pred: Any, model_name: str) -> None:
    matrix = confusion_matrix(y_true, y_pred, labels=LABELS)
    abra, tengely = plt.subplots(figsize=(5, 4))
    kep = tengely.imshow(matrix, cmap="Blues")
    nevek = {
        "logistic_regression": "Logisztikus regresszió",
        "decision_tree": "Döntési fa",
    }
    tengely.set_title(f"Tévesztési mátrix – {nevek.get(model_name, model_name)}")
    tengely.set_xlabel("A modell által becsült kategória")
    tengely.set_ylabel("Valós kategória")
    tengely.set_xticks(range(len(LABELS)), ["Nem spam", "Spam"])
    tengely.set_yticks(range(len(LABELS)), ["Nem spam", "Spam"])

    threshold = matrix.max() / 2 if matrix.size else 0
    for row in range(matrix.shape[0]):
        for column in range(matrix.shape[1]):
            tengely.text(
                column,
                row,
                str(matrix[row, column]),
                ha="center",
                va="center",
                color="white" if matrix[row, column] > threshold else "black",
                fontsize=12,
            )

    abra.colorbar(kep, ax=tengely, fraction=0.046, pad=0.04)
    abra.tight_layout()
    abra.savefig(REPORT_DIR / f"confusion_matrix_{model_name}.png", dpi=160)
    plt.close(abra)


def _save_model_comparison(metrics: dict[str, dict[str, float]]) -> None:
    metric_names = ["precision", "recall", "f1_score", "accuracy"]
    magyar_meronevek = ["Pozitív találatok pontossága", "Érzékenység", "F1-mérték", "Összesített pontosság"]
    model_names = list(metrics)
    x_positions = list(range(len(metric_names)))
    bar_width = 0.34

    figure, axis = plt.subplots(figsize=(9, 5))
    for index, model_name in enumerate(model_names):
        values = [metrics[model_name][metric] for metric in metric_names]
        offsets = [position + (index - (len(model_names) - 1) / 2) * bar_width for position in x_positions]
        bars = axis.bar(offsets, values, width=bar_width, label={"logistic_regression": "Logisztikus regresszió", "decision_tree": "Döntési fa"}.get(model_name, model_name))
        axis.bar_label(bars, fmt="%.2f", padding=2, fontsize=8)

    axis.set_title("A modellek teljesítményének összehasonlítása")
    axis.set_ylabel("Érték (0–1)")
    axis.set_ylim(0, 1.12)
    axis.set_xticks(x_positions, magyar_meronevek, rotation=12, ha="right")
    axis.legend()
    axis.grid(axis="y", alpha=0.25)
    figure.tight_layout()
    figure.savefig(REPORT_DIR / "model_comparison.png", dpi=160)
    plt.close(figure)


def train_and_evaluate() -> dict[str, Any]:
    """Betanítja és azonos teszthalmazon kiértékeli a modelleket, majd menti az eredményeket."""
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    dataset = load_dataset()
    # Először elkülönítünk egy teszthalmazt, amelyet nem használunk modellválasztásra.
    x_train_validation, x_test, y_train_validation, y_test = train_test_split(
        dataset["message"],
        dataset["label"],
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=dataset["label"],
    )

    # A fennmaradó 80%-ot 70% tanító- és 10% ellenőrző halmazra osztjuk.
    x_train, x_validation, y_train, y_validation = train_test_split(
        x_train_validation,
        y_train_validation,
        test_size=0.125,
        random_state=RANDOM_STATE,
        stratify=y_train_validation,
    )

    validation_scores: dict[str, dict[str, float]] = {}
    model_scores: dict[str, dict[str, float]] = {}
    detailed_reports: dict[str, dict[str, Any]] = {}

    # A modell kiválasztása az ellenőrző halmaz alapján történik, nem a végső teszthalmaz alapján.
    for model_name, model in create_models().items():
        model.fit(x_train, y_train)
        validation_predictions = model.predict(x_validation)
        validation_scores[model_name] = _calculate_metrics(
            y_validation, validation_predictions
        )

    best_model_name = max(
        validation_scores,
        key=lambda name: validation_scores[name]["f1_score"],
    )

    # Mindkét modellt újratanítjuk a teljes, 80%-os fejlesztési halmazon, majd egyszer kiértékeljük a teszthalmazon.
    final_models = create_models()
    for model_name, model in final_models.items():
        model.fit(x_train_validation, y_train_validation)
        test_predictions = model.predict(x_test)

        model_scores[model_name] = _calculate_metrics(y_test, test_predictions)
        detailed_reports[model_name] = classification_report(
            y_test,
            test_predictions,
            labels=LABELS,
            output_dict=True,
            zero_division=0,
        )

        joblib.dump(model, MODEL_DIR / f"{model_name}.joblib")
        _save_confusion_matrix(y_test, test_predictions, model_name)

    _save_model_comparison(model_scores)

    summary: dict[str, Any] = {
        "dataset_rows": int(len(dataset)),
        "spam_messages": int((dataset["label"] == "spam").sum()),
        "ham_messages": int((dataset["label"] == "ham").sum()),
        "train_rows": int(len(x_train)),
        "validation_rows": int(len(x_validation)),
        "model_fit_rows": int(len(x_train_validation)),
        "test_rows": int(len(x_test)),
        "random_state": RANDOM_STATE,
        "test_size": TEST_SIZE,
        "positive_class": "spam",
        "best_model": best_model_name,
        "validation_metrics": validation_scores,
        "metrics": model_scores,
        "classification_reports": detailed_reports,
    }

    with (REPORT_DIR / "metrics.json").open("w", encoding="utf-8") as file:
        json.dump(summary, file, ensure_ascii=False, indent=4)

    return summary
