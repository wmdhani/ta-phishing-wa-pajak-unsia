from __future__ import annotations

import argparse
import json
import os
import re
import time
from collections.abc import Callable
from itertools import product
from pathlib import Path
from typing import Any

import joblib
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import shap
from matplotlib.ticker import FuncFormatter, MultipleLocator
from scipy.stats import binomtest
from sklearn.calibration import CalibratedClassifierCV, calibration_curve
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    brier_score_loss,
    confusion_matrix,
    f1_score,
    log_loss,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC

from ml.eksperimen_baseline import STEM_WORD, STOP_WORDS, URL_PATTERN, clean_text

ROOT_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = ROOT_DIR / "04-dataset" / "01-data-mentah"
PRIMARY_CORPUS_PATH = (
    ROOT_DIR / "04-dataset" / "02-data-olahan" / "Dataset Gabungan Utama Biner 1164 Baris.csv"
)
EXTENDED_CORPUS_PATH = (
    ROOT_DIR / "04-dataset" / "02-data-olahan" / "Dataset Gabungan Diperluas Biner 2521 Baris.csv"
)
TAX_CORPUS_PATH = (
    ROOT_DIR / "04-dataset" / "02-data-olahan" / "Dataset Pajak Terkurasi 260 Baris.csv"
)
EVALUATION_DIR = ROOT_DIR / "05-hasil-evaluasi"
PROTOTYPE_DIR = ROOT_DIR / "app" / "backend"
MODEL_PATH = PROTOTYPE_DIR / "model_phishing_pajak.joblib"

APK_PATTERN = re.compile(r"\b[a-z0-9_.-]+\.apk\b")
RANDOM_STATE = 42
CV_SPLITS = 10

sns.set_theme(style="whitegrid", font_scale=1.0)
plt.rcParams.update(
    {
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "figure.facecolor": "#ffffff",
        "axes.facecolor": "#ffffff",
        "axes.edgecolor": "#cbd5e1",
        "axes.linewidth": 0.9,
        "grid.color": "#e2e8f0",
        "grid.alpha": 0.7,
        "font.sans-serif": ["DejaVu Sans", "Arial", "sans-serif"],
    }
)


def _fmt_id(val: float, decimals: int = 1) -> str:
    return f"{val:.{decimals}f}".replace(".", ",")


def _id_decimal_formatter(decimals: int = 1) -> FuncFormatter:
    return FuncFormatter(lambda x, _pos: f"{x:.{decimals}f}".replace(".", ","))


def clean_text_without_entity_tokens(text: str) -> str:
    """Praproses teks Sastrawi tanpa menyisipkan token_apk atau token_url (untuk studi ablatif)."""
    if not isinstance(text, str):
        return ""
    lowered = text.lower()
    without_url = URL_PATTERN.sub(" ", lowered)
    without_apk = APK_PATTERN.sub(" ", without_url)
    only_letters = re.sub(r"[^a-z\s]", " ", without_apk)
    tokens = [word for word in only_letters.split() if word not in STOP_WORDS]
    return " ".join(STEM_WORD(token) for token in tokens)


def load_datasets() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Muat korpus utama, diperluas, dan pajak beserta kolom Sastrawi dan deduplikasi pra-split."""
    df_primary_raw = pd.read_csv(PRIMARY_CORPUS_PATH)
    df_primary_raw["teks_sastrawi"] = df_primary_raw["Teks"].fillna("").astype(str).apply(clean_text)
    df_primary_raw["teks_tanpa_token_entitas"] = (
        df_primary_raw["Teks"].fillna("").astype(str).apply(clean_text_without_entity_tokens)
    )
    df_primary = df_primary_raw.drop_duplicates(subset=["teks_sastrawi"], keep="first").reset_index(
        drop=True
    )
    df_primary.attrs["raw_rows"] = len(df_primary_raw)
    df_primary.attrs["duplicates_removed"] = len(df_primary_raw) - len(df_primary)

    df_extended_raw = pd.read_csv(EXTENDED_CORPUS_PATH)
    df_extended_raw["teks_sastrawi"] = (
        df_extended_raw["Teks"].fillna("").astype(str).apply(clean_text)
    )
    df_extended = df_extended_raw.drop_duplicates(subset=["teks_sastrawi"], keep="first").reset_index(
        drop=True
    )
    df_extended.attrs["raw_rows"] = len(df_extended_raw)
    df_extended.attrs["duplicates_removed"] = len(df_extended_raw) - len(df_extended)

    df_tax_raw = pd.read_csv(TAX_CORPUS_PATH)
    df_tax_raw["teks_sastrawi"] = df_tax_raw["Teks"].fillna("").astype(str).apply(clean_text)
    df_tax = df_tax_raw.drop_duplicates(subset=["teks_sastrawi"], keep="first").reset_index(drop=True)
    df_tax.attrs["raw_rows"] = len(df_tax_raw)
    df_tax.attrs["duplicates_removed"] = len(df_tax_raw) - len(df_tax)
    return df_primary, df_extended, df_tax


def _compute_metrics(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    y_prob: np.ndarray | None = None,
    y_score: np.ndarray | None = None,
) -> dict[str, Any]:
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    metrics: dict[str, Any] = {
        "n_samples": len(y_true),
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision": float(precision_score(y_true, y_pred, zero_division=0)),
        "recall": float(recall_score(y_true, y_pred, zero_division=0)),
        "specificity": float(tn / (tn + fp)) if (tn + fp) > 0 else 0.0,
        "f1": float(f1_score(y_true, y_pred, zero_division=0)),
        "f1_macro": float(f1_score(y_true, y_pred, average="macro", zero_division=0)),
        "tn": int(tn),
        "fp": int(fp),
        "fn": int(fn),
        "tp": int(tp),
        "roc_auc": None,
        "pr_auc": None,
        "brier_score": None,
        "log_loss": None,
    }

    has_both_classes = len(np.unique(y_true)) == 2
    if y_prob is not None:
        if has_both_classes:
            metrics["roc_auc"] = float(roc_auc_score(y_true, y_prob))
            metrics["pr_auc"] = float(average_precision_score(y_true, y_prob))
        metrics["brier_score"] = float(brier_score_loss(y_true, y_prob))
        metrics["log_loss"] = float(log_loss(y_true, np.clip(y_prob, 1e-15, 1 - 1e-15), labels=[0, 1]))
    elif y_score is not None and has_both_classes:
        metrics["roc_auc"] = float(roc_auc_score(y_true, y_score))
        metrics["pr_auc"] = float(average_precision_score(y_true, y_score))

    return metrics


def _compute_holdout_uncertainty_and_significance(
    y_test: np.ndarray,
    pred_svm: np.ndarray,
    proba_svm: np.ndarray,
    pred_rf: np.ndarray,
    proba_rf: np.ndarray,
    n_bootstrap: int = 2000,
) -> dict[str, Any]:
    """Hitung uji McNemar eksak, CI bootstrap 95%, dan pita ketidakpastian [0.2, 0.8]."""
    svm_ok = pred_svm == y_test
    rf_ok = pred_rf == y_test
    b = int(np.sum(svm_ok & (~rf_ok)))
    c = int(np.sum((~svm_ok) & rf_ok))
    discordant = b + c
    p_val = (
        float(binomtest(min(b, c), discordant, p=0.5, alternative="two-sided").pvalue)
        if discordant > 0
        else 1.0
    )

    rng = np.random.default_rng(RANDOM_STATE)
    n = len(y_test)
    svm_acc_boot = np.empty(n_bootstrap, dtype=float)
    rf_acc_boot = np.empty(n_bootstrap, dtype=float)
    svm_f1_boot = np.empty(n_bootstrap, dtype=float)
    rf_f1_boot = np.empty(n_bootstrap, dtype=float)
    for i in range(n_bootstrap):
        idx = rng.integers(0, n, size=n)
        yb = y_test[idx]
        svm_acc_boot[i] = accuracy_score(yb, pred_svm[idx])
        rf_acc_boot[i] = accuracy_score(yb, pred_rf[idx])
        svm_f1_boot[i] = f1_score(yb, pred_svm[idx], zero_division=0)
        rf_f1_boot[i] = f1_score(yb, pred_rf[idx], zero_division=0)

    def _ci_bounds(arr: np.ndarray) -> list[float]:
        lo, hi = np.percentile(arr, [2.5, 97.5])
        return [float(lo), float(hi)]

    svm_unc_count = int(np.sum((proba_svm >= 0.2) & (proba_svm <= 0.8)))
    rf_unc_count = int(np.sum((proba_rf >= 0.2) & (proba_rf <= 0.8)))
    return {
        "mcnemar": {
            "svm_correct_rf_error": b,
            "svm_error_rf_correct": c,
            "discordant_total": discordant,
            "p_value_exact_two_sided": p_val,
        },
        "bootstrap_95ci": {
            "n_bootstrap": n_bootstrap,
            "random_state": RANDOM_STATE,
            "svm_calibrated_accuracy": _ci_bounds(svm_acc_boot),
            "svm_calibrated_f1": _ci_bounds(svm_f1_boot),
            "random_forest_accuracy": _ci_bounds(rf_acc_boot),
            "random_forest_f1": _ci_bounds(rf_f1_boot),
        },
        "uncertainty_band": {
            "lower": 0.2,
            "upper": 0.8,
            "svm_calibrated_count": svm_unc_count,
            "svm_calibrated_ratio": float(svm_unc_count / n) if n else 0.0,
            "random_forest_count": rf_unc_count,
            "random_forest_ratio": float(rf_unc_count / n) if n else 0.0,
        },
    }


def _make_calibrated_svm_pipeline(svm_best_params: dict[str, Any]) -> CalibratedClassifierCV:
    """Bungkus TF-IDF dan LinearSVC dalam Pipeline agar tiap fold kalibrasi Platt terisolasi."""
    base_pipe = Pipeline(
        [
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=3000)),
            ("svm", LinearSVC(random_state=RANDOM_STATE, max_iter=5000, **svm_best_params)),
        ]
    )
    return CalibratedClassifierCV(estimator=base_pipe, method="sigmoid", cv=5)


def _precompute_tfidf_folds(
    texts: pd.Series,
    labels: np.ndarray,
    cv: StratifiedKFold,
    ngram_range: tuple[int, int] = (1, 2),
    max_features: int = 3000,
) -> list[tuple[Any, np.ndarray, Any, np.ndarray]]:
    """Bangun matriks TF-IDF terisolasi per fold di memori untuk mencegah kebocoran data."""
    y_arr = np.asarray(labels)
    folds = []
    for tr_idx, val_idx in cv.split(texts, y_arr):
        vec = TfidfVectorizer(ngram_range=ngram_range, max_features=max_features)
        x_tr_tf = vec.fit_transform(texts.iloc[tr_idx])
        x_val_tf = vec.transform(texts.iloc[val_idx])
        folds.append((x_tr_tf, y_arr[tr_idx], x_val_tf, y_arr[val_idx]))
    return folds


def _evaluate_cv_folds(
    folds: list[tuple[Any, np.ndarray, Any, np.ndarray]],
    clf_factory: Callable[[], Any],
    return_train_f1: bool = False,
) -> dict[str, float]:
    """Evaluasi model pada daftar fold TF-IDF yang sudah diprakomputasi di memori."""
    acc_scores: list[float] = []
    prec_scores: list[float] = []
    rec_scores: list[float] = []
    f1_scores: list[float] = []
    f1_macro_scores: list[float] = []
    auc_scores: list[float] = []
    train_f1_scores: list[float] = []
    fit_times: list[float] = []

    for x_tr_tf, y_tr, x_val_tf, y_val in folds:
        t0 = time.perf_counter()
        clf = clf_factory()
        clf.fit(x_tr_tf, y_tr)
        fit_times.append(time.perf_counter() - t0)

        y_pred = clf.predict(x_val_tf)
        y_score = (
            clf.predict_proba(x_val_tf)[:, 1]
            if hasattr(clf, "predict_proba")
            else clf.decision_function(x_val_tf)
        )

        acc_scores.append(float(accuracy_score(y_val, y_pred)))
        prec_scores.append(float(precision_score(y_val, y_pred, zero_division=0)))
        rec_scores.append(float(recall_score(y_val, y_pred, zero_division=0)))
        f1_scores.append(float(f1_score(y_val, y_pred, zero_division=0)))
        f1_macro_scores.append(float(f1_score(y_val, y_pred, average="macro", zero_division=0)))
        if len(np.unique(y_val)) == 2:
            auc_scores.append(float(roc_auc_score(y_val, y_score)))
        if return_train_f1:
            train_pred = clf.predict(x_tr_tf)
            train_f1_scores.append(float(f1_score(y_tr, train_pred, zero_division=0)))

    ddof = 1 if len(acc_scores) > 1 else 0
    return {
        "accuracy_mean": float(np.mean(acc_scores)),
        "accuracy_std": float(np.std(acc_scores, ddof=ddof)),
        "precision_mean": float(np.mean(prec_scores)),
        "precision_std": float(np.std(prec_scores, ddof=ddof)),
        "recall_mean": float(np.mean(rec_scores)),
        "recall_std": float(np.std(rec_scores, ddof=ddof)),
        "f1_mean": float(np.mean(f1_scores)),
        "f1_std": float(np.std(f1_scores, ddof=ddof)),
        "f1_macro_mean": float(np.mean(f1_macro_scores)),
        "f1_macro_std": float(np.std(f1_macro_scores, ddof=ddof)),
        "roc_auc_mean": float(np.mean(auc_scores)) if auc_scores else 0.0,
        "roc_auc_std": float(np.std(auc_scores, ddof=ddof)) if len(auc_scores) > 1 else 0.0,
        "mean_train_f1": float(np.mean(train_f1_scores)) if train_f1_scores else 0.0,
        "mean_fit_time_sec": float(np.mean(fit_times)),
    }


def _run_grid_over_folds(
    folds: list[tuple[Any, np.ndarray, Any, np.ndarray]],
    model_label: str,
    param_grid: dict[str, list[Any]],
    clf_builder: Callable[[dict[str, Any]], Any],
) -> tuple[dict[str, Any], dict[str, float], pd.DataFrame]:
    """Lakukan pencarian grid pada fold terpraproses dan urutkan berdasarkan F1 rata-rata."""
    param_names = list(param_grid.keys())
    candidates: list[dict[str, Any]] = []
    for combo in product(*param_grid.values()):
        params = dict(zip(param_names, combo, strict=True))
        cv_summary = _evaluate_cv_folds(
            folds, lambda p=params: clf_builder(p), return_train_f1=True
        )
        candidates.append({"params": params, "summary": cv_summary})

    candidates.sort(
        key=lambda item: (
            item["summary"]["f1_mean"],
            item["summary"]["accuracy_mean"],
            item["summary"]["roc_auc_mean"],
        ),
        reverse=True,
    )

    rows = []
    for rank, item in enumerate(candidates, start=1):
        s = item["summary"]
        rows.append(
            {
                "model": model_label,
                "rank_test_f1": rank,
                "params": json.dumps(item["params"], sort_keys=True),
                "mean_test_f1": s["f1_mean"],
                "std_test_f1": s["f1_std"],
                "mean_test_accuracy": s["accuracy_mean"],
                "std_test_accuracy": s["accuracy_std"],
                "mean_test_precision": s["precision_mean"],
                "mean_test_recall": s["recall_mean"],
                "mean_test_f1_macro": s["f1_macro_mean"],
                "mean_test_roc_auc": s["roc_auc_mean"],
                "mean_train_f1": s["mean_train_f1"],
                "mean_fit_time_sec": s["mean_fit_time_sec"],
            }
        )

    best_candidate = candidates[0]
    return best_candidate["params"], best_candidate["summary"], pd.DataFrame(rows)


def _run_stage1_baseline(
    df_primary: pd.DataFrame,
    idx_train: np.ndarray,
    idx_test: np.ndarray,
    folds_train: list[tuple[Any, np.ndarray, Any, np.ndarray]],
) -> dict[str, Any]:
    """Reproduksi baseline holdout 80:20 dan evaluasi 10-Fold Stratified CV default."""
    x_train = df_primary.loc[idx_train, "teks_sastrawi"]
    x_test = df_primary.loc[idx_test, "teks_sastrawi"]
    y_train = df_primary.loc[idx_train, "label"].to_numpy()
    y_test = df_primary.loc[idx_test, "label"].to_numpy()

    vec = TfidfVectorizer(ngram_range=(1, 2), max_features=3000)
    x_train_tf = vec.fit_transform(x_train)
    x_test_tf = vec.transform(x_test)

    svm_base = LinearSVC(random_state=RANDOM_STATE)
    svm_base.fit(x_train_tf, y_train)
    svm_pred = svm_base.predict(x_test_tf)
    svm_score = svm_base.decision_function(x_test_tf)

    rf_base = RandomForestClassifier(n_estimators=200, random_state=RANDOM_STATE)
    rf_base.fit(x_train_tf, y_train)
    rf_pred = rf_base.predict(x_test_tf)
    rf_prob = rf_base.predict_proba(x_test_tf)[:, 1]

    svm_cv = _evaluate_cv_folds(folds_train, lambda: LinearSVC(random_state=RANDOM_STATE))
    rf_cv = _evaluate_cv_folds(
        folds_train, lambda: RandomForestClassifier(n_estimators=200, random_state=RANDOM_STATE)
    )

    return {
        "svm_linear": _compute_metrics(y_test, svm_pred, y_score=svm_score),
        "random_forest": _compute_metrics(y_test, rf_pred, y_prob=rf_prob),
        "cv_10fold_default": {"svm_linear": svm_cv, "random_forest": rf_cv},
        "holdout_pred_svm_baseline": svm_pred,
    }


def _run_stage2_and_3_tuning_calibration(
    df_primary: pd.DataFrame,
    idx_train: np.ndarray,
    idx_test: np.ndarray,
    folds_train: list[tuple[Any, np.ndarray, Any, np.ndarray]],
) -> dict[str, Any]:
    """Jalankan pencarian grid 10-Fold terisolasi pada 927 data latih dan kalibrasi Platt pada LinearSVC."""
    x_train = df_primary.loc[idx_train, "teks_sastrawi"]
    x_test = df_primary.loc[idx_test, "teks_sastrawi"]
    y_train = df_primary.loc[idx_train, "label"].to_numpy()
    y_test = df_primary.loc[idx_test, "label"].to_numpy()

    svm_best_params, svm_cv_summary, svm_grid_df = _run_grid_over_folds(
        folds_train,
        "SVM_Linear",
        {"C": [0.1, 0.25, 0.5, 1.0, 2.0, 5.0], "class_weight": [None, "balanced"]},
        lambda p: LinearSVC(random_state=RANDOM_STATE, max_iter=5000, **p),
    )
    rf_best_params, rf_cv_summary, rf_grid_df = _run_grid_over_folds(
        folds_train,
        "Random_Forest",
        {
            "n_estimators": [100, 200, 300],
            "max_depth": [None, 30],
            "min_samples_split": [2, 5],
            "class_weight": [None, "balanced"],
        },
        lambda p: RandomForestClassifier(random_state=RANDOM_STATE, **p),
    )
    grid_df = pd.concat([svm_grid_df, rf_grid_df], ignore_index=True)

    vec_main = TfidfVectorizer(ngram_range=(1, 2), max_features=3000)
    x_train_tf = vec_main.fit_transform(x_train)
    x_test_tf = vec_main.transform(x_test)

    svm_tuned = LinearSVC(random_state=RANDOM_STATE, max_iter=5000, **svm_best_params)
    svm_tuned.fit(x_train_tf, y_train)
    svm_tuned_pred = svm_tuned.predict(x_test_tf)
    svm_tuned_score = svm_tuned.decision_function(x_test_tf)

    svm_calibrated = _make_calibrated_svm_pipeline(svm_best_params)
    svm_calibrated.fit(x_train, y_train)
    cal_pred = svm_calibrated.predict(x_test)
    cal_proba_all = svm_calibrated.predict_proba(x_test)
    cal_proba = cal_proba_all[:, 1]

    rf_tuned = RandomForestClassifier(random_state=RANDOM_STATE, **rf_best_params)
    rf_tuned.fit(x_train_tf, y_train)
    rf_tuned_pred = rf_tuned.predict(x_test_tf)
    rf_tuned_proba = rf_tuned.predict_proba(x_test_tf)[:, 1]

    holdout_stats = _compute_holdout_uncertainty_and_significance(
        y_test, cal_pred, cal_proba, rf_tuned_pred, rf_tuned_proba
    )

    return {
        "best_params": {"svm_linear": svm_best_params, "random_forest": rf_best_params},
        "cv_10fold_tuned": {"svm_linear": svm_cv_summary, "random_forest": rf_cv_summary},
        "holdout_tuned": {
            "svm_linear": _compute_metrics(y_test, svm_tuned_pred, y_score=svm_tuned_score),
            "svm_calibrated": _compute_metrics(y_test, cal_pred, y_prob=cal_proba),
            "random_forest": _compute_metrics(y_test, rf_tuned_pred, y_prob=rf_tuned_proba),
        },
        "holdout_stats": holdout_stats,
        "grid_df": grid_df,
        "models_holdout": {
            "vectorizer": vec_main,
            "svm_tuned": svm_tuned,
            "svm_calibrated": svm_calibrated,
            "rf_tuned": rf_tuned,
            "x_train_tf": x_train_tf,
            "x_test_tf": x_test_tf,
        },
        "holdout_arrays": {
            "y_test": y_test,
            "pred_svm_calibrated": cal_pred,
            "proba_svm_calibrated_matrix": cal_proba_all,
            "proba_svm_calibrated": cal_proba,
            "pred_rf_tuned": rf_tuned_pred,
            "proba_rf_tuned": rf_tuned_proba,
        },
    }


def _run_ablation_study(
    df_primary: pd.DataFrame,
    idx_train: np.ndarray,
    idx_test: np.ndarray,
    svm_best_params: dict[str, Any],
    rf_best_params: dict[str, Any],
) -> pd.DataFrame:
    """Bandingkan 6 skenario praproses dan TF-IDF secara adil pada 10-Fold CV dan holdout."""
    configs = [
        ("1_Tanpa_Token_Entitas", "teks_tanpa_token_entitas", (1, 2), 3000),
        ("2_Tanpa_Sastrawi", "clean_text", (1, 2), 3000),
        ("3_Unigram_Saja", "teks_sastrawi", (1, 1), 3000),
        ("4_Utama_MaxFeatures_1500", "teks_sastrawi", (1, 2), 1500),
        ("5_Konfigurasi_Utama_3000", "teks_sastrawi", (1, 2), 3000),
        ("6_Utama_MaxFeatures_5000", "teks_sastrawi", (1, 2), 5000),
    ]

    cv = StratifiedKFold(n_splits=CV_SPLITS, shuffle=True, random_state=RANDOM_STATE)
    y_train = df_primary.loc[idx_train, "label"].to_numpy()
    y_test = df_primary.loc[idx_test, "label"].to_numpy()
    rows = []

    for config_name, col_name, ngram_range, max_features in configs:
        x_train = df_primary.loc[idx_train, col_name].fillna("").astype(str)
        x_test = df_primary.loc[idx_test, col_name].fillna("").astype(str)

        folds_cfg = _precompute_tfidf_folds(
            x_train, y_train, cv, ngram_range=ngram_range, max_features=max_features
        )
        vec = TfidfVectorizer(ngram_range=ngram_range, max_features=max_features)
        x_train_tf = vec.fit_transform(x_train)
        x_test_tf = vec.transform(x_test)
        actual_vocab = len(vec.vocabulary_)

        for model_name, clf_factory in (
            (
                "SVM_Linear",
                lambda: LinearSVC(random_state=RANDOM_STATE, max_iter=5000, **svm_best_params),
            ),
            (
                "Random_Forest",
                lambda: RandomForestClassifier(random_state=RANDOM_STATE, **rf_best_params),
            ),
        ):
            cv_res = _evaluate_cv_folds(folds_cfg, clf_factory)
            model = clf_factory()
            model.fit(x_train_tf, y_train)
            y_pred = model.predict(x_test_tf)
            holdout_m = _compute_metrics(y_test, y_pred)

            rows.append(
                {
                    "konfigurasi": config_name,
                    "kolom_teks": col_name,
                    "ngram_range": str(ngram_range),
                    "max_features": max_features,
                    "vocab_aktual": actual_vocab,
                    "model": model_name,
                    "cv10_accuracy_mean": cv_res["accuracy_mean"],
                    "cv10_f1_mean": cv_res["f1_mean"],
                    "cv10_f1_std": cv_res["f1_std"],
                    "holdout_accuracy": holdout_m["accuracy"],
                    "holdout_precision": holdout_m["precision"],
                    "holdout_recall": holdout_m["recall"],
                    "holdout_f1": holdout_m["f1"],
                    "holdout_f1_macro": holdout_m["f1_macro"],
                }
            )

    return pd.DataFrame(rows)


def _run_stage4_domain_and_cross_corpus(
    df_primary: pd.DataFrame,
    df_extended: pd.DataFrame,
    df_tax: pd.DataFrame,
    idx_train: np.ndarray,
    idx_test: np.ndarray,
    stage2_3: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Evaluasi bias kata kunci pajak, kontrol tanpa korpus pajak, zero-shot eksternal, dan korpus 2.519."""
    svm_best_params = stage2_3["best_params"]["svm_linear"]
    rf_best_params = stage2_3["best_params"]["random_forest"]
    holdout_arr = stage2_3["holdout_arrays"]

    # Stage 4A: Subset Korpus_Pajak_Terverifikasi pada holdout 232 + kontrol tanpa korpus pajak + CV 260
    df_test = df_primary.loc[idx_test].copy()
    tax_mask = (df_test["sumber"] == "Korpus_Pajak_Terverifikasi").to_numpy()
    x_test_tax = df_test.loc[tax_mask, "teks_sastrawi"]
    y_test_tax = holdout_arr["y_test"][tax_mask]

    train_general_mask = (
        df_primary.loc[idx_train, "sumber"] != "Korpus_Pajak_Terverifikasi"
    ).to_numpy()
    x_train_gen = df_primary.loc[idx_train[train_general_mask], "teks_sastrawi"]
    y_train_gen = df_primary.loc[idx_train[train_general_mask], "label"].to_numpy()

    svm_gen_cal = _make_calibrated_svm_pipeline(svm_best_params)
    svm_gen_cal.fit(x_train_gen, y_train_gen)
    vec_gen = TfidfVectorizer(ngram_range=(1, 2), max_features=3000)
    x_train_gen_tf = vec_gen.fit_transform(x_train_gen)
    rf_gen = RandomForestClassifier(random_state=RANDOM_STATE, **rf_best_params)
    rf_gen.fit(x_train_gen_tf, y_train_gen)

    tax_ctrl_svm = _compute_metrics(
        y_test_tax,
        svm_gen_cal.predict(x_test_tax),
        y_prob=svm_gen_cal.predict_proba(x_test_tax)[:, 1],
    )
    tax_ctrl_rf = _compute_metrics(
        y_test_tax,
        rf_gen.predict(vec_gen.transform(x_test_tax)),
        y_prob=rf_gen.predict_proba(vec_gen.transform(x_test_tax))[:, 1],
    )

    tax_holdout_svm = _compute_metrics(
        y_test_tax,
        holdout_arr["pred_svm_calibrated"][tax_mask],
        y_prob=holdout_arr["proba_svm_calibrated"][tax_mask],
    )
    tax_holdout_rf = _compute_metrics(
        y_test_tax,
        holdout_arr["pred_rf_tuned"][tax_mask],
        y_prob=holdout_arr["proba_rf_tuned"][tax_mask],
    )

    cv = StratifiedKFold(n_splits=CV_SPLITS, shuffle=True, random_state=RANDOM_STATE)
    x_tax = df_tax["teks_sastrawi"]
    y_tax = df_tax["label"].to_numpy()
    tax_folds = _precompute_tfidf_folds(x_tax, y_tax, cv, ngram_range=(1, 2), max_features=3000)

    tax_cv_svm = _evaluate_cv_folds(
        tax_folds, lambda: LinearSVC(random_state=RANDOM_STATE, max_iter=5000, **svm_best_params)
    )
    tax_cv_rf = _evaluate_cv_folds(
        tax_folds, lambda: RandomForestClassifier(random_state=RANDOM_STATE, **rf_best_params)
    )

    # Fit model produksi pada korpus utama terdeduplikasi (untuk Stage 4B & ekspor joblib)
    vec_full = TfidfVectorizer(ngram_range=(1, 2), max_features=3000)
    x_full_tf = vec_full.fit_transform(df_primary["teks_sastrawi"])
    y_full = df_primary["label"].to_numpy()

    svm_full_linear = LinearSVC(random_state=RANDOM_STATE, max_iter=5000, **svm_best_params)
    svm_full_linear.fit(x_full_tf, y_full)

    svm_full_cal = _make_calibrated_svm_pipeline(svm_best_params)
    svm_full_cal.fit(df_primary["teks_sastrawi"], y_full)

    rf_full = RandomForestClassifier(random_state=RANDOM_STATE, **rf_best_params)
    rf_full.fit(x_full_tf, y_full)

    # Stage 4B: Uji zero-shot langsung dari korpus mentah eksternal agar jumlah duplikat tercatat akurat
    df_theo = pd.read_csv(RAW_DATA_DIR / "Theodorus 2021 Korpus SMS Spam IEEE.csv")
    df_theo_bin = df_theo[df_theo["Label"].isin([0, 2])].copy()
    df_theo_bin["Teks"] = df_theo_bin["Text"].astype(str).str.strip()
    df_theo_bin["label"] = df_theo_bin["Label"].map({0: 0, 2: 1})
    df_theo_bin["sumber"] = "Korpus_Umum_Theodorus2021_IEEE"

    df_saragih = pd.read_csv(RAW_DATA_DIR / "Saragih 2024 Korpus SMS Spam Indo.csv")
    df_saragih["kat_clean"] = df_saragih["Jenis_spam"].astype(str).str.strip().str.lower()
    df_saragih_bin = df_saragih[df_saragih["kat_clean"].isin(["non-spam", "penipuan"])].copy()
    df_saragih_bin["Teks"] = df_saragih_bin["pesan"].astype(str).str.strip()
    df_saragih_bin["label"] = df_saragih_bin["kat_clean"].map({"non-spam": 0, "penipuan": 1})
    df_saragih_bin["sumber"] = "Korpus_Umum_Saragih2024"

    df_ext_raw = pd.concat(
        [
            df_theo_bin[["Teks", "label", "sumber"]],
            df_saragih_bin[["Teks", "label", "sumber"]],
        ],
        ignore_index=True,
    )
    df_ext_raw["teks_sastrawi"] = df_ext_raw["Teks"].fillna("").astype(str).apply(clean_text)
    df_ext_unique = df_ext_raw.drop_duplicates(subset=["teks_sastrawi"], keep="first").copy()
    internal_duplicates_removed = int(len(df_ext_raw) - len(df_ext_unique))

    external_sources = {"Korpus_Umum_Theodorus2021_IEEE", "Korpus_Umum_Saragih2024"}
    primary_seen_texts = set(df_primary["teks_sastrawi"])
    df_ext_unseen = df_ext_unique[~df_ext_unique["teks_sastrawi"].isin(primary_seen_texts)].copy()
    overlap_removed = int(len(df_ext_unique) - len(df_ext_unseen))

    x_ext_tf = vec_full.transform(df_ext_unseen["teks_sastrawi"])
    y_ext = df_ext_unseen["label"].to_numpy()

    ext_svm_pred = svm_full_cal.predict(df_ext_unseen["teks_sastrawi"])
    ext_svm_prob = svm_full_cal.predict_proba(df_ext_unseen["teks_sastrawi"])[:, 1]
    ext_rf_pred = rf_full.predict(x_ext_tf)
    ext_rf_prob = rf_full.predict_proba(x_ext_tf)[:, 1]

    per_source_ext: dict[str, Any] = {}
    for src_name in sorted(external_sources):
        mask = (df_ext_unseen["sumber"] == src_name).to_numpy()
        per_source_ext[src_name] = {
            "svm_calibrated": _compute_metrics(y_ext[mask], ext_svm_pred[mask], y_prob=ext_svm_prob[mask]),
            "random_forest": _compute_metrics(y_ext[mask], ext_rf_pred[mask], y_prob=ext_rf_prob[mask]),
        }

    # Stage 4C: Evaluasi penuh korpus diperluas terdeduplikasi (Holdout 80:20 + 10-Fold CV)
    x_2521 = df_extended["teks_sastrawi"]
    y_2521 = df_extended["label"].to_numpy()
    idx_tr_2521, idx_te_2521 = train_test_split(
        df_extended.index.to_numpy(),
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=y_2521,
    )
    vec_2521 = TfidfVectorizer(ngram_range=(1, 2), max_features=3000)
    x_tr_2521_tf = vec_2521.fit_transform(x_2521.loc[idx_tr_2521])
    x_te_2521_tf = vec_2521.transform(x_2521.loc[idx_te_2521])

    svm_2521_cal = _make_calibrated_svm_pipeline(svm_best_params)
    svm_2521_cal.fit(x_2521.loc[idx_tr_2521], y_2521[idx_tr_2521])
    rf_2521 = RandomForestClassifier(random_state=RANDOM_STATE, **rf_best_params)
    rf_2521.fit(x_tr_2521_tf, y_2521[idx_tr_2521])

    holdout_2521_svm = _compute_metrics(
        y_2521[idx_te_2521],
        svm_2521_cal.predict(x_2521.loc[idx_te_2521]),
        y_prob=svm_2521_cal.predict_proba(x_2521.loc[idx_te_2521])[:, 1],
    )
    holdout_2521_rf = _compute_metrics(
        y_2521[idx_te_2521],
        rf_2521.predict(x_te_2521_tf),
        y_prob=rf_2521.predict_proba(x_te_2521_tf)[:, 1],
    )

    ext_folds = _precompute_tfidf_folds(x_2521, y_2521, cv, ngram_range=(1, 2), max_features=3000)
    cv_2521_svm = _evaluate_cv_folds(
        ext_folds, lambda: LinearSVC(random_state=RANDOM_STATE, max_iter=5000, **svm_best_params)
    )
    cv_2521_rf = _evaluate_cv_folds(
        ext_folds, lambda: RandomForestClassifier(random_state=RANDOM_STATE, **rf_best_params)
    )

    stage4_summary = {
        "tax_subset": {
            "holdout_tax_rows": int(tax_mask.sum()),
            "general_only_train_rows": len(x_train_gen),
            "holdout_general_only_svm_calibrated": tax_ctrl_svm,
            "holdout_general_only_random_forest": tax_ctrl_rf,
            "holdout_svm_calibrated": tax_holdout_svm,
            "holdout_random_forest": tax_holdout_rf,
            "cv_10fold_tax_260_svm": tax_cv_svm,
            "cv_10fold_tax_260_rf": tax_cv_rf,
        },
        "external_cross_corpus": {
            "raw_external_rows": len(df_ext_raw),
            "internal_duplicates_removed": internal_duplicates_removed,
            "unique_external_rows": len(df_ext_unique),
            "overlap_with_primary_removed": overlap_removed,
            "unseen_external_rows": len(df_ext_unseen),
            "combined_svm_calibrated": _compute_metrics(y_ext, ext_svm_pred, y_prob=ext_svm_prob),
            "combined_random_forest": _compute_metrics(y_ext, ext_rf_pred, y_prob=ext_rf_prob),
            "per_source": per_source_ext,
        },
        "extended_2521": {
            "n_total": len(df_extended),
            "n_train": len(idx_tr_2521),
            "n_test": len(idx_te_2521),
            "holdout_svm_calibrated": holdout_2521_svm,
            "holdout_random_forest": holdout_2521_rf,
            "cv_10fold_svm": cv_2521_svm,
            "cv_10fold_rf": cv_2521_rf,
        },
    }
    full_models = {
        "vectorizer": vec_full,
        "svm_linear": svm_full_linear,
        "svm_calibrated": svm_full_cal,
        "random_forest": rf_full,
    }
    return stage4_summary, full_models


def _build_feature_and_error_tables(
    df_primary: pd.DataFrame,
    idx_test: np.ndarray,
    stage1: dict[str, Any],
    stage2_3: dict[str, Any],
) -> tuple[pd.DataFrame, pd.DataFrame]:
    models = stage2_3["models_holdout"]
    vec: TfidfVectorizer = models["vectorizer"]
    svm_tuned: LinearSVC = models["svm_tuned"]
    rf_tuned: RandomForestClassifier = models["rf_tuned"]

    feature_names = vec.get_feature_names_out()
    coefs = svm_tuned.coef_.ravel()
    pos_idx = np.argsort(coefs)[::-1][:25]
    neg_idx = np.argsort(coefs)[:25]
    rf_imp = rf_tuned.feature_importances_
    rf_idx = np.argsort(rf_imp)[::-1][:25]

    feature_rows = []
    for rank, i in enumerate(pos_idx, start=1):
        feature_rows.append(
            {"model_kelompok": "SVM_Positif_Phishing", "rank": rank, "fitur": str(feature_names[i]), "skor": float(coefs[i])}
        )
    for rank, i in enumerate(neg_idx, start=1):
        feature_rows.append(
            {"model_kelompok": "SVM_Negatif_Resmi", "rank": rank, "fitur": str(feature_names[i]), "skor": float(coefs[i])}
        )
    for rank, i in enumerate(rf_idx, start=1):
        feature_rows.append(
            {"model_kelompok": "RF_Importance", "rank": rank, "fitur": str(feature_names[i]), "skor": float(rf_imp[i])}
        )
    df_features = pd.DataFrame(feature_rows)

    arr = stage2_3["holdout_arrays"]
    y_test = arr["y_test"]
    pred_svm_base = stage1["holdout_pred_svm_baseline"]
    pred_svm_cal = arr["pred_svm_calibrated"]
    prob_svm_cal = arr["proba_svm_calibrated"]
    pred_rf = arr["pred_rf_tuned"]
    prob_rf = arr["proba_rf_tuned"]

    df_test = df_primary.loc[idx_test].copy()
    df_test["indeks_korpus"] = idx_test
    df_test["label_aktual"] = y_test
    df_test["pred_svm_baseline"] = pred_svm_base
    df_test["pred_svm_calibrated"] = pred_svm_cal
    df_test["prob_svm_calibrated"] = np.round(prob_svm_cal, 6)
    df_test["pred_rf_tuned"] = pred_rf
    df_test["prob_rf_tuned"] = np.round(prob_rf, 6)

    err_svm = df_test["pred_svm_calibrated"] != df_test["label_aktual"]
    err_rf = df_test["pred_rf_tuned"] != df_test["label_aktual"]
    err_base = df_test["pred_svm_baseline"] != df_test["label_aktual"]
    df_err = df_test[err_svm | err_rf | err_base].copy()

    def _label_error_source(row: pd.Series) -> str:
        b_err = row["pred_svm_baseline"] != row["label_aktual"]
        s_err = row["pred_svm_calibrated"] != row["label_aktual"]
        r_err = row["pred_rf_tuned"] != row["label_aktual"]
        if s_err and r_err:
            return "Keduanya"
        if s_err and b_err:
            return "SVM_Baseline_dan_Terkalibrasi"
        if s_err:
            return "SVM_Terkalibrasi_Saja"
        if r_err and b_err:
            return "SVM_Baseline_dan_RF_Tuned"
        if r_err:
            return "RF_Tuned_Saja"
        return "SVM_Baseline_Saja"

    df_err["kesalahan_pada"] = df_err.apply(_label_error_source, axis=1)
    cols = [
        "indeks_korpus",
        "sumber",
        "kategori_modus",
        "label_aktual",
        "pred_svm_baseline",
        "pred_svm_calibrated",
        "prob_svm_calibrated",
        "pred_rf_tuned",
        "prob_rf_tuned",
        "kesalahan_pada",
        "Teks",
        "teks_sastrawi",
    ]
    return df_features, df_err[cols].reset_index(drop=True)


def _extract_positive_shap(raw_values: Any) -> np.ndarray:
    """Normalisasi keluaran SHAP biner menjadi matriks 2D untuk kelas positif (Phishing = 1)."""
    if isinstance(raw_values, list):
        return np.asarray(raw_values[1], dtype=float)
    arr = np.asarray(raw_values, dtype=float)
    if arr.ndim == 3:
        return arr[:, :, 1]
    return arr


def _compute_shap_table(stage2_3: dict[str, Any], top_n: int = 20) -> pd.DataFrame:
    """Hitung kontribusi SHAP global pada data holdout untuk SVM Linear dan Random Forest."""
    models = stage2_3["models_holdout"]
    feature_names = models["vectorizer"].get_feature_names_out()
    x_train_tf = models["x_train_tf"]
    x_test_tf = models["x_test_tf"]
    x_test_dense = x_test_tf.toarray()

    svm_masker = shap.maskers.Independent(x_train_tf, max_samples=x_train_tf.shape[0])
    svm_shap = _extract_positive_shap(
        shap.LinearExplainer(models["svm_tuned"], svm_masker).shap_values(x_test_tf)
    )
    rf_background = shap.sample(x_train_tf.toarray(), 100, random_state=RANDOM_STATE)
    rf_shap = _extract_positive_shap(
        shap.TreeExplainer(
            models["rf_tuned"],
            data=rf_background,
            feature_perturbation="interventional",
        ).shap_values(x_test_dense)
    )

    rows: list[dict[str, Any]] = []
    for model_label, shap_matrix in (
        ("SVM_Linear_SHAP", svm_shap),
        ("Random_Forest_SHAP", rf_shap),
    ):
        mean_abs = np.abs(shap_matrix).mean(axis=0)
        mean_signed = shap_matrix.mean(axis=0)
        top_idx = np.argsort(mean_abs)[::-1][:top_n]
        for rank, idx in enumerate(top_idx, start=1):
            present_mask = x_test_dense[:, idx] > 0
            signed_val = (
                float(shap_matrix[present_mask, idx].mean())
                if present_mask.any()
                else float(mean_signed[idx])
            )
            rows.append(
                {
                    "model": model_label,
                    "rank": rank,
                    "fitur": str(feature_names[idx]),
                    "mean_abs_shap": float(mean_abs[idx]),
                    "mean_shap_signed": signed_val,
                    "arah_dominan": "Phishing" if signed_val >= 0 else "Resmi/Normal",
                }
            )
    return pd.DataFrame(rows)


def _generate_plots(
    stage2_3: dict[str, Any],
    stage4: dict[str, Any],
    df_features: pd.DataFrame,
    df_shap: pd.DataFrame,
    out_dir: Path,
) -> None:
    arr = stage2_3["holdout_arrays"]
    y_test = arr["y_test"]
    pred_svm = arr["pred_svm_calibrated"]
    prob_svm = arr["proba_svm_calibrated"]
    pred_rf = arr["pred_rf_tuned"]
    prob_rf = arr["proba_rf_tuned"]

    cal_metrics = stage2_3["holdout_tuned"]
    svm_m = cal_metrics["svm_calibrated"]
    rf_m = cal_metrics["random_forest"]

    # Gambar 1: Confusion Matrix Komparasi (Holdout n=232)
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.35), facecolor="white")
    class_labels = ["Normal / Resmi (0)", "Phishing (1)"]
    for ax, title, y_pred, cmap in (
        (
            axes[0],
            f"(a) LinearSVC (Platt)\nAkurasi {_fmt_id(svm_m['accuracy'] * 100, 2)}%",
            pred_svm,
            "Blues",
        ),
        (
            axes[1],
            f"(b) Random Forest (Tuned)\nAkurasi {_fmt_id(rf_m['accuracy'] * 100, 2)}%",
            pred_rf,
            "Greens",
        ),
    ):
        cm = confusion_matrix(y_test, y_pred, labels=[0, 1])
        cm_pct = cm / cm.sum(axis=1, keepdims=True) * 100
        annots = np.array(
            [[f"{cm[r, c]}\n({_fmt_id(cm_pct[r, c], 1)}%)" for c in range(2)] for r in range(2)]
        )
        sns.heatmap(
            cm,
            annot=annots,
            fmt="",
            cmap=cmap,
            cbar=False,
            xticklabels=class_labels,
            yticklabels=class_labels,
            annot_kws={"size": 11.5, "weight": "bold"},
            linewidths=0.8,
            linecolor="#ffffff",
            ax=ax,
        )
        ax.set_title(title, fontsize=10, fontweight="bold", pad=8)
        ax.set_xlabel("Label Prediksi", fontsize=9.5, labelpad=6)
        ax.set_ylabel("Label Aktual", fontsize=9.5, labelpad=6)
        ax.tick_params(labelsize=8.8)
    fig.tight_layout(pad=1.0, w_pad=1.8)
    fig.savefig(
        out_dir / "Gambar_Evaluasi_1_Confusion_Matrix_Komparasi.png",
        bbox_inches="tight",
        facecolor="white",
    )
    plt.close(fig)

    # Gambar 2: Kurva ROC dan Precision-Recall
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.55), facecolor="white")
    fpr_s, tpr_s, _ = roc_curve(y_test, prob_svm)
    fpr_r, tpr_r, _ = roc_curve(y_test, prob_rf)
    axes[0].plot(
        fpr_s,
        tpr_s,
        lw=2.3,
        color="#1d4ed8",
        label=f"LinearSVC (AUC = {_fmt_id(svm_m['roc_auc'], 4)})",
    )
    axes[0].plot(
        fpr_r,
        tpr_r,
        lw=2.3,
        color="#0f766e",
        linestyle="--",
        label=f"Random Forest (AUC = {_fmt_id(rf_m['roc_auc'], 4)})",
    )
    axes[0].plot(
        [0, 1],
        [0, 1],
        lw=1.2,
        color="#94a3b8",
        linestyle=":",
        label="Garis Acak (0,5000)",
    )
    axes[0].set_title("(a) Kurva ROC (Holdout n = 232)", fontsize=10, fontweight="bold", pad=7)
    axes[0].set_xlabel("False Positive Rate", fontsize=9.2)
    axes[0].set_ylabel("True Positive Rate (Recall)", fontsize=9.2)
    axes[0].xaxis.set_major_formatter(_id_decimal_formatter(1))
    axes[0].yaxis.set_major_formatter(_id_decimal_formatter(1))
    axes[0].tick_params(labelsize=8.5)
    axes[0].legend(loc="lower right", fontsize=8.3, frameon=True, facecolor="white")
    sns.despine(ax=axes[0])

    prec_s, rec_s, _ = precision_recall_curve(y_test, prob_svm)
    prec_r, rec_r, _ = precision_recall_curve(y_test, prob_rf)
    axes[1].plot(
        rec_s,
        prec_s,
        lw=2.3,
        color="#1d4ed8",
        label=f"LinearSVC (PR-AUC = {_fmt_id(svm_m['pr_auc'], 4)})",
    )
    axes[1].plot(
        rec_r,
        prec_r,
        lw=2.3,
        color="#0f766e",
        linestyle="--",
        label=f"Random Forest (PR-AUC = {_fmt_id(rf_m['pr_auc'], 4)})",
    )
    axes[1].set_title("(b) Kurva Precision-Recall", fontsize=10, fontweight="bold", pad=7)
    axes[1].set_xlabel("Recall (Sensitivitas)", fontsize=9.2)
    axes[1].set_ylabel("Precision (Presisi)", fontsize=9.2)
    axes[1].set_ylim(0.5, 1.03)
    axes[1].xaxis.set_major_formatter(_id_decimal_formatter(1))
    axes[1].yaxis.set_major_formatter(_id_decimal_formatter(1))
    axes[1].tick_params(labelsize=8.5)
    axes[1].legend(loc="lower left", fontsize=8.3, frameon=True, facecolor="white")
    sns.despine(ax=axes[1])

    fig.tight_layout(pad=1.0, w_pad=1.8)
    fig.savefig(
        out_dir / "Gambar_Evaluasi_2_Kurva_ROC_dan_PR.png",
        bbox_inches="tight",
        facecolor="white",
    )
    plt.close(fig)

    # Gambar 3: Kalibrasi Probabilitas Platt (Reliability Diagram + Distribusi)
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.7), facecolor="white")
    prob_true_s, prob_pred_s = calibration_curve(y_test, prob_svm, n_bins=10, strategy="uniform")
    prob_true_r, prob_pred_r = calibration_curve(y_test, prob_rf, n_bins=10, strategy="uniform")

    axes[0].plot([0, 1], [0, 1], "k:", lw=1.3, label="Kalibrasi Sempurna")
    axes[0].plot(
        prob_pred_s,
        prob_true_s,
        "s-",
        lw=2.0,
        markersize=5,
        color="#1d4ed8",
        label=f"LinearSVC Platt (Brier={_fmt_id(svm_m['brier_score'], 4)})",
    )
    axes[0].plot(
        prob_pred_r,
        prob_true_r,
        "o--",
        lw=2.0,
        markersize=5,
        color="#0f766e",
        label=f"RF Tuned (Brier={_fmt_id(rf_m['brier_score'], 4)})",
    )
    axes[0].set_title("(a) Kurva Reliabilitas (10 Bin)", fontsize=10, fontweight="bold", pad=7)
    axes[0].set_xlabel("Rata-rata Probabilitas Prediksi", fontsize=9.2)
    axes[0].set_ylabel("Proporsi Positif Aktual", fontsize=9.2)
    axes[0].xaxis.set_major_formatter(_id_decimal_formatter(1))
    axes[0].yaxis.set_major_formatter(_id_decimal_formatter(1))
    axes[0].tick_params(labelsize=8.5)
    axes[0].legend(loc="lower right", fontsize=8.0, frameon=True, facecolor="white")
    sns.despine(ax=axes[0])

    axes[1].axvspan(0.2, 0.8, color="#fef3c7", alpha=0.55, zorder=0)
    axes[1].hist(
        prob_svm,
        bins=15,
        alpha=0.62,
        color="#1d4ed8",
        label="LinearSVC (Platt)",
        edgecolor="white",
        zorder=2,
    )
    axes[1].hist(
        prob_rf,
        bins=15,
        alpha=0.58,
        color="#0f766e",
        label="Random Forest (Tuned)",
        edgecolor="white",
        zorder=3,
    )
    axes[1].text(
        0.50,
        92,
        "Zona Ragu (0,2–0,8)\nSVM: 9,48% | RF: 25,43%",
        ha="center",
        va="top",
        fontsize=8.0,
        color="#78350f",
        bbox={"boxstyle": "round,pad=0.35", "facecolor": "#fffbeb", "edgecolor": "#f59e0b", "lw": 0.8},
    )
    axes[1].set_title(
        f"(b) Distribusi Probabilitas (n = {svm_m['n_samples']})",
        fontsize=10,
        fontweight="bold",
        pad=7,
    )
    axes[1].set_xlabel("Probabilitas Kelas Phishing (P = 1)", fontsize=9.2)
    axes[1].set_ylabel("Jumlah Pesan", fontsize=9.2)
    axes[1].set_ylim(0, 128)
    axes[1].xaxis.set_major_formatter(_id_decimal_formatter(1))
    axes[1].tick_params(labelsize=8.5)
    axes[1].legend(loc="upper center", fontsize=8.2, frameon=True, facecolor="white")
    sns.despine(ax=axes[1])

    fig.tight_layout(pad=1.0, w_pad=1.8)
    fig.savefig(
        out_dir / "Gambar_Evaluasi_3_Kalibrasi_Probabilitas_Platt.png",
        bbox_inches="tight",
        facecolor="white",
    )
    plt.close(fig)

    # Gambar 4: Top Fitur SVM vs Random Forest
    top_pos = df_features[df_features["model_kelompok"] == "SVM_Positif_Phishing"].head(10)
    top_neg = df_features[df_features["model_kelompok"] == "SVM_Negatif_Resmi"].head(10)
    svm_plot_df = pd.concat([top_pos, top_neg], ignore_index=True).sort_values("skor")
    rf_plot_df = df_features[df_features["model_kelompok"] == "RF_Importance"].head(12).sort_values("skor")

    fig, axes = plt.subplots(1, 2, figsize=(7.8, 4.9), facecolor="white")
    svm_colors = ["#c81e1e" if val > 0 else "#2563eb" for val in svm_plot_df["skor"]]
    axes[0].barh(svm_plot_df["fitur"], svm_plot_df["skor"], color=svm_colors, height=0.72)
    axes[0].axvline(0, color="#334155", lw=1.0)
    axes[0].set_title(
        "(a) Top-10 Positif & Negatif LinearSVC\n(Merah: Phishing | Biru: Resmi/Normal)",
        fontsize=9.8,
        fontweight="bold",
        pad=7,
    )
    axes[0].set_xlabel("Bobot Koefisien Hyperplane", fontsize=9.2)
    axes[0].xaxis.set_major_formatter(_id_decimal_formatter(1))
    axes[0].tick_params(labelsize=9.0)
    sns.despine(ax=axes[0])

    axes[1].barh(rf_plot_df["fitur"], rf_plot_df["skor"], color="#0f766e", height=0.72)
    axes[1].set_title(
        "(b) Top-12 Fitur Random Forest\n(Mean Decrease in Impurity)",
        fontsize=9.8,
        fontweight="bold",
        pad=7,
    )
    axes[1].set_xlabel("Skor Gini Importance", fontsize=9.2)
    axes[1].xaxis.set_major_formatter(_id_decimal_formatter(2))
    axes[1].tick_params(labelsize=9.0)
    sns.despine(ax=axes[1])

    fig.tight_layout(pad=1.0, w_pad=2.0)
    fig.savefig(
        out_dir / "Gambar_Evaluasi_4_Bobot_Fitur_Teratas.png",
        bbox_inches="tight",
        facecolor="white",
    )
    plt.close(fig)

    # Gambar 5: Komparasi Lintas Korpus (Accuracy & F1-Score)
    ext_n = stage4["external_cross_corpus"]["unseen_external_rows"]
    tax_n = stage4["tax_subset"]["holdout_tax_rows"]
    regimes = [
        f"Holdout\n(n={svm_m['n_samples']})",
        f"Kontrol\n(n={tax_n})",
        f"Pajak\n(n={tax_n})",
        f"Eksternal\n(n={f'{ext_n:,}'.replace(',', '.')})",
        f"Diperluas\n(n={stage4['extended_2521']['n_test']})",
    ]
    svm_acc = [
        svm_m["accuracy"] * 100,
        stage4["tax_subset"]["holdout_general_only_svm_calibrated"]["accuracy"] * 100,
        stage4["tax_subset"]["holdout_svm_calibrated"]["accuracy"] * 100,
        stage4["external_cross_corpus"]["combined_svm_calibrated"]["accuracy"] * 100,
        stage4["extended_2521"]["holdout_svm_calibrated"]["accuracy"] * 100,
    ]
    rf_acc = [
        rf_m["accuracy"] * 100,
        stage4["tax_subset"]["holdout_general_only_random_forest"]["accuracy"] * 100,
        stage4["tax_subset"]["holdout_random_forest"]["accuracy"] * 100,
        stage4["external_cross_corpus"]["combined_random_forest"]["accuracy"] * 100,
        stage4["extended_2521"]["holdout_random_forest"]["accuracy"] * 100,
    ]
    svm_f1 = [
        svm_m["f1"] * 100,
        stage4["tax_subset"]["holdout_general_only_svm_calibrated"]["f1"] * 100,
        stage4["tax_subset"]["holdout_svm_calibrated"]["f1"] * 100,
        stage4["external_cross_corpus"]["combined_svm_calibrated"]["f1"] * 100,
        stage4["extended_2521"]["holdout_svm_calibrated"]["f1"] * 100,
    ]
    rf_f1 = [
        rf_m["f1"] * 100,
        stage4["tax_subset"]["holdout_general_only_random_forest"]["f1"] * 100,
        stage4["tax_subset"]["holdout_random_forest"]["f1"] * 100,
        stage4["external_cross_corpus"]["combined_random_forest"]["f1"] * 100,
        stage4["extended_2521"]["holdout_random_forest"]["f1"] * 100,
    ]

    x_pos = np.arange(len(regimes))
    width = 0.39
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.85), facecolor="white")
    handles = None
    labels = None
    for ax, metric_label, sub_title, vals_s, vals_r in (
        (axes[0], "Akurasi (%)", "(a) Perbandingan Akurasi Lintas Skenario", svm_acc, rf_acc),
        (axes[1], "F1-Score (%)", "(b) Perbandingan F1-Score Lintas Skenario", svm_f1, rf_f1),
    ):
        b1 = ax.bar(x_pos - width / 2, vals_s, width, label="LinearSVC (Platt)", color="#1d4ed8")
        b2 = ax.bar(x_pos + width / 2, vals_r, width, label="Random Forest (Tuned)", color="#0f766e")
        if handles is None:
            handles, labels = ax.get_legend_handles_labels()
        for bars, dx in ((b1, -1.5), (b2, 1.5)):
            for bar in bars:
                h = bar.get_height()
                ax.annotate(
                    _fmt_id(h, 1),
                    xy=(bar.get_x() + bar.get_width() / 2, h),
                    xytext=(dx, 3),
                    textcoords="offset points",
                    ha="center",
                    va="bottom",
                    fontsize=7.1,
                    fontweight="bold",
                    color="#1e293b",
                )
        ax.set_xticks(x_pos)
        ax.set_xticklabels(regimes, fontsize=8.3)
        ax.set_ylim(0, 114)
        ax.set_ylabel(metric_label, fontsize=9.2)
        ax.set_title(sub_title, fontsize=9.8, fontweight="bold", pad=8)
        ax.tick_params(axis="y", labelsize=8.5)
        sns.despine(ax=ax)

    if handles and labels:
        fig.legend(
            handles,
            labels,
            loc="upper center",
            ncol=2,
            frameon=False,
            fontsize=9.2,
            bbox_to_anchor=(0.5, 1.02),
        )
    fig.tight_layout(rect=(0, 0, 1, 0.93), pad=0.9, w_pad=1.6)
    fig.savefig(
        out_dir / "Gambar_Evaluasi_5_Komparasi_Lintas_Korpus.png",
        bbox_inches="tight",
        facecolor="white",
    )
    plt.close(fig)

    # Gambar 6: Komparasi SHAP Global (SVM Linear vs Random Forest)
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 5.0), facecolor="white")
    for ax, model_key, title in (
        (
            axes[0],
            "SVM_Linear_SHAP",
            "(a) Top-15 Fitur SHAP: LinearSVC\n(Merah: Phishing | Biru: Resmi/Normal)",
        ),
        (
            axes[1],
            "Random_Forest_SHAP",
            "(b) Top-15 Fitur SHAP: Random Forest\n(Seluruh Top-15 Berkontribusi ke Kelas Phishing)",
        ),
    ):
        sub = df_shap[df_shap["model"] == model_key].head(15).sort_values("mean_abs_shap")
        colors = ["#c81e1e" if val >= 0 else "#2563eb" for val in sub["mean_shap_signed"]]
        ax.barh(sub["fitur"], sub["mean_abs_shap"], color=colors, height=0.72)
        ax.set_title(title, fontsize=9.8, fontweight="bold", pad=7)
        ax.set_xlabel("Rata-rata |Nilai SHAP| (Holdout)", fontsize=9.2)
        if model_key == "Random_Forest_SHAP":
            ax.xaxis.set_major_locator(MultipleLocator(0.01))
        ax.xaxis.set_major_formatter(_id_decimal_formatter(2))
        ax.tick_params(labelsize=9.0)
        sns.despine(ax=ax)

    fig.tight_layout(pad=1.0, w_pad=2.0)
    fig.savefig(
        out_dir / "Gambar_Evaluasi_6_SHAP_Komparasi.png",
        bbox_inches="tight",
        facecolor="white",
    )
    plt.close(fig)


def regenerate_plots_from_saved_artifacts() -> None:
    """Render ulang 6 grafik evaluasi dari artefak CSV/JSON final tanpa menimpa hasil eksperimen."""
    summary_path = EVALUATION_DIR / "json" / "ringkasan_eksperimen_lengkap.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    df_features = pd.read_csv(EVALUATION_DIR / "csv" / "fitur_teratas_svm_vs_rf.csv")
    df_shap = pd.read_csv(EVALUATION_DIR / "csv" / "shap_fitur_teratas_svm_vs_rf.csv")

    df_primary, _, _ = load_datasets()
    idx_train, idx_test = train_test_split(
        df_primary.index.to_numpy(),
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=df_primary["label"].to_numpy(),
    )
    x_train = df_primary.loc[idx_train, "teks_sastrawi"].to_numpy()
    y_train = df_primary.loc[idx_train, "label"].to_numpy()
    x_test = df_primary.loc[idx_test, "teks_sastrawi"].to_numpy()
    y_test = df_primary.loc[idx_test, "label"].to_numpy()

    best_params = summary["tuning"]["best_params"]
    svm_cal = _make_calibrated_svm_pipeline(best_params["svm_linear"])
    svm_cal.fit(x_train, y_train)
    pred_svm = svm_cal.predict(x_test)
    prob_svm = svm_cal.predict_proba(x_test)[:, 1]

    vec = TfidfVectorizer(ngram_range=(1, 2), max_features=3000)
    x_tr_tf = vec.fit_transform(x_train)
    x_te_tf = vec.transform(x_test)
    rf = RandomForestClassifier(random_state=RANDOM_STATE, **best_params["random_forest"])
    rf.fit(x_tr_tf, y_train)
    pred_rf = rf.predict(x_te_tf)
    prob_rf = rf.predict_proba(x_te_tf)[:, 1]

    stage2_3 = {
        "holdout_arrays": {
            "y_test": y_test,
            "pred_svm_calibrated": pred_svm,
            "proba_svm_calibrated": prob_svm,
            "pred_rf_tuned": pred_rf,
            "proba_rf_tuned": prob_rf,
        },
        "holdout_tuned": {
            "svm_calibrated": summary["calibration"]["svm_calibrated"],
            "random_forest": summary["calibration"]["random_forest"],
        },
    }
    stage4 = {
        "tax_subset": summary["tax_subset"],
        "external_cross_corpus": summary["external_cross_corpus"],
        "extended_2521": summary["extended_2521"],
    }
    out_dir = EVALUATION_DIR / "gambar"
    out_dir.mkdir(parents=True, exist_ok=True)
    _generate_plots(stage2_3, stage4, df_features, df_shap, out_dir)


def _build_main_comparison_table(
    stage1: dict[str, Any],
    stage2_3: dict[str, Any],
    stage4: dict[str, Any],
    counts: dict[str, int],
) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    n_train = counts["train_rows"]
    n_tax = counts["tax_rows"]
    n_extended = counts["extended_rows"]

    def _add_holdout_row(tahap: str, model_label: str, m: dict[str, Any]) -> None:
        rows.append(
            {
                "tahap_evaluasi": tahap,
                "model": model_label,
                "n_sampel": m["n_samples"],
                "accuracy": round(m["accuracy"], 4),
                "precision": round(m["precision"], 4),
                "recall": round(m["recall"], 4),
                "f1": round(m["f1"], 4),
                "f1_macro": round(m["f1_macro"], 4),
                "roc_auc": round(m["roc_auc"], 4) if m["roc_auc"] is not None else None,
                "pr_auc": round(m["pr_auc"], 4) if m["pr_auc"] is not None else None,
                "brier_score": round(m["brier_score"], 5) if m["brier_score"] is not None else None,
                "log_loss": round(m["log_loss"], 5) if m["log_loss"] is not None else None,
                "tn": m["tn"],
                "fp": m["fp"],
                "fn": m["fn"],
                "tp": m["tp"],
            }
        )

    def _add_cv_row(tahap: str, model_label: str, n_samples: int, cv_m: dict[str, float]) -> None:
        rows.append(
            {
                "tahap_evaluasi": tahap,
                "model": model_label,
                "n_sampel": n_samples,
                "accuracy": round(cv_m["accuracy_mean"], 4),
                "precision": round(cv_m["precision_mean"], 4),
                "recall": round(cv_m["recall_mean"], 4),
                "f1": round(cv_m["f1_mean"], 4),
                "f1_macro": round(cv_m["f1_macro_mean"], 4),
                "roc_auc": round(cv_m["roc_auc_mean"], 4),
                "pr_auc": None,
                "brier_score": None,
                "log_loss": None,
                "tn": None,
                "fp": None,
                "fn": None,
                "tp": None,
            }
        )

    _add_holdout_row("Tahap 1: Baseline Holdout 80:20", "SVM Linear (Default)", stage1["svm_linear"])
    _add_holdout_row("Tahap 1: Baseline Holdout 80:20", "Random Forest (Default n=200)", stage1["random_forest"])
    _add_cv_row("Tahap 1: 10-Fold CV Default (Latih)", "SVM Linear (Default)", n_train, stage1["cv_10fold_default"]["svm_linear"])
    _add_cv_row("Tahap 1: 10-Fold CV Default (Latih)", "Random Forest (Default n=200)", n_train, stage1["cv_10fold_default"]["random_forest"])

    _add_cv_row("Tahap 2: 10-Fold CV Tuned (Latih)", "SVM Linear (Tuned)", n_train, stage2_3["cv_10fold_tuned"]["svm_linear"])
    _add_cv_row("Tahap 2: 10-Fold CV Tuned (Latih)", "Random Forest (Tuned)", n_train, stage2_3["cv_10fold_tuned"]["random_forest"])
    _add_holdout_row("Tahap 3: Holdout Tuned & Kalibrasi", "SVM Linear (Tuned)", stage2_3["holdout_tuned"]["svm_linear"])
    _add_holdout_row("Tahap 3: Holdout Tuned & Kalibrasi", "SVM Linear (Platt Sigmoid)", stage2_3["holdout_tuned"]["svm_calibrated"])
    _add_holdout_row("Tahap 3: Holdout Tuned & Kalibrasi", "Random Forest (Tuned)", stage2_3["holdout_tuned"]["random_forest"])

    _add_holdout_row(
        "Tahap 4A: Kontrol Tanpa Korpus Pajak (SMS Umum Saja)",
        "SVM Linear (Platt Sigmoid)",
        stage4["tax_subset"]["holdout_general_only_svm_calibrated"],
    )
    _add_holdout_row(
        "Tahap 4A: Kontrol Tanpa Korpus Pajak (SMS Umum Saja)",
        "Random Forest (Tuned)",
        stage4["tax_subset"]["holdout_general_only_random_forest"],
    )
    _add_holdout_row("Tahap 4A: Subset Pajak Holdout", "SVM Linear (Platt Sigmoid)", stage4["tax_subset"]["holdout_svm_calibrated"])
    _add_holdout_row("Tahap 4A: Subset Pajak Holdout", "Random Forest (Tuned)", stage4["tax_subset"]["holdout_random_forest"])
    _add_cv_row(f"Tahap 4A: 10-Fold CV Korpus Pajak {n_tax}", "SVM Linear (Tuned)", n_tax, stage4["tax_subset"]["cv_10fold_tax_260_svm"])
    _add_cv_row(f"Tahap 4A: 10-Fold CV Korpus Pajak {n_tax}", "Random Forest (Tuned)", n_tax, stage4["tax_subset"]["cv_10fold_tax_260_rf"])

    _add_holdout_row("Tahap 4B: Zero-Shot Eksternal (Unseen)", "SVM Linear (Platt Sigmoid)", stage4["external_cross_corpus"]["combined_svm_calibrated"])
    _add_holdout_row("Tahap 4B: Zero-Shot Eksternal (Unseen)", "Random Forest (Tuned)", stage4["external_cross_corpus"]["combined_random_forest"])

    _add_holdout_row(f"Tahap 4C: Holdout Korpus Diperluas {n_extended} (80:20)", "SVM Linear (Platt Sigmoid)", stage4["extended_2521"]["holdout_svm_calibrated"])
    _add_holdout_row(f"Tahap 4C: Holdout Korpus Diperluas {n_extended} (80:20)", "Random Forest (Tuned)", stage4["extended_2521"]["holdout_random_forest"])
    _add_cv_row(f"Tahap 4C: 10-Fold CV Korpus Diperluas {n_extended}", "SVM Linear (Tuned)", n_extended, stage4["extended_2521"]["cv_10fold_svm"])
    _add_cv_row(f"Tahap 4C: 10-Fold CV Korpus Diperluas {n_extended}", "Random Forest (Tuned)", n_extended, stage4["extended_2521"]["cv_10fold_rf"])

    return pd.DataFrame(rows)


def _format_pct(val: float | None) -> str:
    return f"{val * 100:.2f}%" if val is not None else "-"


def _build_markdown_report(
    stage1: dict[str, Any],
    stage2_3: dict[str, Any],
    df_ablation: pd.DataFrame,
    stage4: dict[str, Any],
    df_features: pd.DataFrame,
    df_shap: pd.DataFrame,
    df_errors: pd.DataFrame,
    counts: dict[str, int],
    runtime_sec: float,
) -> str:
    b_svm = stage1["svm_linear"]
    b_rf = stage1["random_forest"]
    t_cv_svm = stage2_3["cv_10fold_tuned"]["svm_linear"]
    t_cv_rf = stage2_3["cv_10fold_tuned"]["random_forest"]
    h_svm = stage2_3["holdout_tuned"]["svm_calibrated"]
    h_rf = stage2_3["holdout_tuned"]["random_forest"]
    tax_s = stage4["tax_subset"]
    ext_s = stage4["external_cross_corpus"]
    e2521 = stage4["extended_2521"]

    svm_params_str = json.dumps(stage2_3["best_params"]["svm_linear"])
    rf_params_str = json.dumps(stage2_3["best_params"]["random_forest"])

    ablation_lines = [
        "| Konfigurasi | Model | CV10 F1 Mean | CV10 Acc Mean | Holdout Acc | Holdout F1 |",
        "| :--- | :--- | ---: | ---: | ---: | ---: |",
    ]
    for _, row in df_ablation.iterrows():
        ablation_lines.append(
            f"| {row['konfigurasi']} | {row['model']} | {row['cv10_f1_mean'] * 100:.2f}% | "
            f"{row['cv10_accuracy_mean'] * 100:.2f}% | {row['holdout_accuracy'] * 100:.2f}% | {row['holdout_f1'] * 100:.2f}% |"
        )

    top_pos = ", ".join(
        f"`{r['fitur']}` ({r['skor']:.3f})"
        for _, r in df_features[df_features["model_kelompok"] == "SVM_Positif_Phishing"].head(8).iterrows()
    )
    top_neg = ", ".join(
        f"`{r['fitur']}` ({r['skor']:.3f})"
        for _, r in df_features[df_features["model_kelompok"] == "SVM_Negatif_Resmi"].head(8).iterrows()
    )
    top_rf = ", ".join(
        f"`{r['fitur']}` ({r['skor']:.4f})"
        for _, r in df_features[df_features["model_kelompok"] == "RF_Importance"].head(8).iterrows()
    )
    top_shap_svm = ", ".join(
        f"`{r['fitur']}` ({r['mean_abs_shap']:.4f}, {r['arah_dominan']})"
        for _, r in df_shap[df_shap["model"] == "SVM_Linear_SHAP"].head(8).iterrows()
    )
    top_shap_rf = ", ".join(
        f"`{r['fitur']}` ({r['mean_abs_shap']:.4f}, {r['arah_dominan']})"
        for _, r in df_shap[df_shap["model"] == "Random_Forest_SHAP"].head(8).iterrows()
    )

    err_lines = []
    for _, r in df_errors.iterrows():
        snippet = str(r["Teks"]).replace("\n", " ").replace("|", "/")[:110]
        err_lines.append(
            f"- `idx={r['indeks_korpus']}` | `{r['sumber']}` | `{r['kategori_modus']}` | "
            f"Aktual={r['label_aktual']}, SVM={r['pred_svm_calibrated']} (p={r['prob_svm_calibrated']:.3f}), "
            f"RF={r['pred_rf_tuned']} (p={r['prob_rf_tuned']:.3f}) | `{snippet}`"
        )
    if not err_lines:
        err_lines.append("- Tidak ada kesalahan prediksi pada kedua model di himpunan uji.")

    theo_svm = ext_s["per_source"]["Korpus_Umum_Theodorus2021_IEEE"]["svm_calibrated"]
    saragih_svm = ext_s["per_source"]["Korpus_Umum_Saragih2024"]["svm_calibrated"]
    h_stats = stage2_3["holdout_stats"]
    mcnemar = h_stats["mcnemar"]
    boot_svm_acc = h_stats["bootstrap_95ci"]["svm_calibrated_accuracy"]
    unc = h_stats["uncertainty_band"]

    return "\n".join(
        [
            "# Laporan Hasil Eksperimen Komparasi SVM Linear dan Random Forest",
            "",
            f"Seluruh rangkaian eksperimen dijalankan secara otomatis oleh `ml/eksperimen_komparasi.py` dengan total waktu komputasi **{runtime_sec:.2f} detik**.",
            "",
            f"## 1. Reproduksi Baseline (Holdout 80:20 Korpus Utama {counts['primary_rows']} Baris Unik dari {counts['primary_raw_rows']} Mentah)",
            "",
            f"- **SVM Linear (Default):** Akurasi **{_format_pct(b_svm['accuracy'])}**, Precision {_format_pct(b_svm['precision'])}, Recall {_format_pct(b_svm['recall'])}, F1-Score {_format_pct(b_svm['f1'])} (TN={b_svm['tn']}, FP={b_svm['fp']}, FN={b_svm['fn']}, TP={b_svm['tp']}).",
            f"- **Random Forest (Default `n_estimators=200`):** Akurasi **{_format_pct(b_rf['accuracy'])}**, Precision {_format_pct(b_rf['precision'])}, Recall {_format_pct(b_rf['recall'])}, F1-Score {_format_pct(b_rf['f1'])} (TN={b_rf['tn']}, FP={b_rf['fp']}, FN={b_rf['fn']}, TP={b_rf['tp']}).",
            "",
            f"## 2. Hyperparameter Tuning & Stratified 10-Fold Cross-Validation ({counts['train_rows']} Data Latih)",
            "",
            f"- **Parameter Optimal SVM Linear:** `{svm_params_str}` -> 10-Fold CV F1-Score **{t_cv_svm['f1_mean'] * 100:.2f}% ± {t_cv_svm['f1_std'] * 100:.2f}%**, Akurasi **{t_cv_svm['accuracy_mean'] * 100:.2f}%**, ROC-AUC **{t_cv_svm['roc_auc_mean']:.4f}**.",
            f"- **Parameter Optimal Random Forest:** `{rf_params_str}` -> 10-Fold CV F1-Score **{t_cv_rf['f1_mean'] * 100:.2f}% ± {t_cv_rf['f1_std'] * 100:.2f}%**, Akurasi **{t_cv_rf['accuracy_mean'] * 100:.2f}%**, ROC-AUC **{t_cv_rf['roc_auc_mean']:.4f}**.",
            "",
            f"## 3. Kalibrasi Probabilitas Platt Scaling & Evaluasi Holdout Final (n = {counts['test_rows']})",
            "",
            "| Model | Akurasi | Precision | Recall | F1-Score | ROC-AUC | PR-AUC | Brier Score | Log Loss |",
            "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
            f"| SVM Linear (Platt Sigmoid) | {_format_pct(h_svm['accuracy'])} | {_format_pct(h_svm['precision'])} | {_format_pct(h_svm['recall'])} | {_format_pct(h_svm['f1'])} | {h_svm['roc_auc']:.4f} | {h_svm['pr_auc']:.4f} | {h_svm['brier_score']:.5f} | {h_svm['log_loss']:.5f} |",
            f"| Random Forest (Tuned) | {_format_pct(h_rf['accuracy'])} | {_format_pct(h_rf['precision'])} | {_format_pct(h_rf['recall'])} | {_format_pct(h_rf['f1'])} | {h_rf['roc_auc']:.4f} | {h_rf['pr_auc']:.4f} | {h_rf['brier_score']:.5f} | {h_rf['log_loss']:.5f} |",
            "",
            f"- **Uji Signifikansi & Ketidakpastian Holdout:** McNemar eksak dua sisi (`b={mcnemar['svm_correct_rf_error']}`, `c={mcnemar['svm_error_rf_correct']}`) menghasilkan `p = {mcnemar['p_value_exact_two_sided']:.4f}`; *bootstrap* 95% CI akurasi `SVM` sebesar **{_format_pct(boot_svm_acc[0])}–{_format_pct(boot_svm_acc[1])}**; serta jumlah skor di pita ragu `[0,2, 0,8]` sebanyak **{unc['svm_calibrated_count']}** ({_format_pct(unc['svm_calibrated_ratio'])}) untuk SVM berbanding **{unc['random_forest_count']}** ({_format_pct(unc['random_forest_ratio'])}) untuk Random Forest.",
            "",
            "## 4. Studi Ablatif Praproses dan Representasi Fitur TF-IDF",
            "",
            *ablation_lines,
            "",
            "## 5. Ketahanan Bias Kata Kunci Pajak & Uji Generalisasi Lintas-Korpus",
            "",
            f"- **Kontrol Tanpa Korpus Pajak (Latih {tax_s['general_only_train_rows']} SMS Umum, Uji Pajak n = {tax_s['holdout_tax_rows']}):** SVM Platt hanya meraih Akurasi **{_format_pct(tax_s['holdout_general_only_svm_calibrated']['accuracy'])}** (Precision {_format_pct(tax_s['holdout_general_only_svm_calibrated']['precision'])}, Recall {_format_pct(tax_s['holdout_general_only_svm_calibrated']['recall'])}, F1 {_format_pct(tax_s['holdout_general_only_svm_calibrated']['f1'])}, FP={tax_s['holdout_general_only_svm_calibrated']['fp']}, FN={tax_s['holdout_general_only_svm_calibrated']['fn']}), sedangkan Random Forest hanya meraih Akurasi **{_format_pct(tax_s['holdout_general_only_random_forest']['accuracy'])}** (Precision {_format_pct(tax_s['holdout_general_only_random_forest']['precision'])}, Recall {_format_pct(tax_s['holdout_general_only_random_forest']['recall'])}, F1 {_format_pct(tax_s['holdout_general_only_random_forest']['f1'])}, FP={tax_s['holdout_general_only_random_forest']['fp']}, FN={tax_s['holdout_general_only_random_forest']['fn']}).",
            f"- **Subset Khusus Pajak pada Holdout (Korpus Seimbang, n = {tax_s['holdout_tax_rows']}):** SVM Platt mencapai Akurasi **{_format_pct(tax_s['holdout_svm_calibrated']['accuracy'])}** (F1 {_format_pct(tax_s['holdout_svm_calibrated']['f1'])}, FP={tax_s['holdout_svm_calibrated']['fp']}, FN={tax_s['holdout_svm_calibrated']['fn']}), sedangkan Random Forest mencapai Akurasi **{_format_pct(tax_s['holdout_random_forest']['accuracy'])}** (F1 {_format_pct(tax_s['holdout_random_forest']['f1'])}, FP={tax_s['holdout_random_forest']['fp']}, FN={tax_s['holdout_random_forest']['fn']}).",
            f"- **10-Fold Stratified CV Khusus Korpus Pajak ({counts['tax_rows']} baris):** SVM mencapai F1 **{tax_s['cv_10fold_tax_260_svm']['f1_mean'] * 100:.2f}%** (Akurasi **{tax_s['cv_10fold_tax_260_svm']['accuracy_mean'] * 100:.2f}%**); Random Forest mencapai F1 **{tax_s['cv_10fold_tax_260_rf']['f1_mean'] * 100:.2f}%** (Akurasi **{tax_s['cv_10fold_tax_260_rf']['accuracy_mean'] * 100:.2f}%**).",
            f"- **Uji Zero-Shot Lintas-Korpus Eksternal (n = {ext_s['unseen_external_rows']} unik, dari {ext_s['raw_external_rows']} mentah setelah menghapus {ext_s['internal_duplicates_removed']} duplikat internal dan {ext_s['overlap_with_primary_removed']} tumpang tindih dengan korpus utama):** SVM Platt mencapai Akurasi **{_format_pct(ext_s['combined_svm_calibrated']['accuracy'])}** (F1 {_format_pct(ext_s['combined_svm_calibrated']['f1'])}), sedangkan Random Forest mencapai Akurasi **{_format_pct(ext_s['combined_random_forest']['accuracy'])}** (F1 {_format_pct(ext_s['combined_random_forest']['f1'])}).",
            f"- **Evaluasi Korpus Diperluas {counts['extended_rows']} Baris Unik (Holdout n = {e2521['n_test']}):** SVM Platt mencapai Akurasi **{_format_pct(e2521['holdout_svm_calibrated']['accuracy'])}** (F1 {_format_pct(e2521['holdout_svm_calibrated']['f1'])}) dengan 10-Fold CV F1 **{e2521['cv_10fold_svm']['f1_mean'] * 100:.2f}%**; Random Forest mencapai Akurasi **{_format_pct(e2521['holdout_random_forest']['accuracy'])}** (F1 {_format_pct(e2521['holdout_random_forest']['f1'])}) dengan 10-Fold CV F1 **{e2521['cv_10fold_rf']['f1_mean'] * 100:.2f}%**.",
            "",
            f"## 6. Interpretabilitas Fitur Teratas & Analisis Kesalahan (n = {counts['test_rows']})",
            "",
            f"- **Indikator Phishing Terkuat SVM Linear (+):** {top_pos}",
            f"- **Indikator Resmi/Normal Terkuat SVM Linear (-):** {top_neg}",
            f"- **Fitur Terpenting Random Forest (Gini):** {top_rf}",
            f"- **Top-8 Fitur SHAP SVM Linear (Holdout):** {top_shap_svm}",
            f"- **Top-8 Fitur SHAP Random Forest (Holdout):** {top_shap_rf}",
            f"- **Jumlah Sampel Salah Prediksi (gabungan SVM/RF pada holdout):** {len(df_errors)} baris (rincian lengkap tersedia di `analisis_kesalahan_prediksi.csv`).",
            "",
            *err_lines,
            "",
            "## 7. Catatan Metodologis dan Batas Interpretasi",
            "",
            f"- **Stabilitas Lintas-Lipatan vs Varians Holdout Tunggal:** SVM Linear unggul konsisten pada seluruh skenario 10-Fold CV (korpus utama `{t_cv_svm['f1_mean'] * 100:.2f}%` vs `{t_cv_rf['f1_mean'] * 100:.2f}%`, korpus pajak `{tax_s['cv_10fold_tax_260_svm']['f1_mean'] * 100:.2f}%` vs `{tax_s['cv_10fold_tax_260_rf']['f1_mean'] * 100:.2f}%`, korpus diperluas `{e2521['cv_10fold_svm']['f1_mean'] * 100:.2f}%` vs `{e2521['cv_10fold_rf']['f1_mean'] * 100:.2f}%`), holdout korpus diperluas (`{_format_pct(e2521['holdout_svm_calibrated']['accuracy'])}` vs `{_format_pct(e2521['holdout_random_forest']['accuracy'])}`), zero-shot eksternal (F1 `{_format_pct(ext_s['combined_svm_calibrated']['f1'])}` vs `{_format_pct(ext_s['combined_random_forest']['f1'])}`), ROC-AUC/PR-AUC (`{h_svm['roc_auc']:.4f}`/`{h_svm['pr_auc']:.4f}` vs `{h_rf['roc_auc']:.4f}`/`{h_rf['pr_auc']:.4f}`), serta Brier Score (`{h_svm['brier_score']:.5f}` vs `{h_rf['brier_score']:.5f}`). Selisih 1–2 sampel pada ambang diskrit `0.5` di holdout utama (`n = {counts['test_rows']}`) berada dalam rentang simpangan baku CV (`±{t_cv_svm['f1_std'] * 100:.2f}%`).",
            "- **Interpretasi Studi Ablatif & Token Generik `token_url`:** Konfigurasi utama (`teks_sastrawi`, bigram `(1, 2)`, `3.000` fitur) dipilih karena meraih rata-rata F1 10-Fold CV tertinggi pada SVM (`97.16%`), mengungguli skenario tanpa token entitas (`95.81%`) dan unigram saja (`95.94%`). Variasi pada holdout tunggal (`1_Tanpa_Token_Entitas` `97.84%`) dipengaruhi ukuran uji (`1` sampel = `0.43%`) serta penyamaran domain resmi `pajak.go.id` dan tautan penipu ke satu token generik `token_url`.",
            "- **Justifikasi Empiris Lapisan Heuristik Purwarupa (`idx=960` & `idx=1082`):** Kasus `idx=960` (pesan `.apk` bergaya birokratis formal dengan `p_svm = 0.424`) dan `idx=1082` (siaran resmi pemadanan NIK bermuatan `www.pajak.go.id` dengan `p_svm = 0.551`) membuktikan keterbatasan TF-IDF murni dan menjustifikasi aturan hibrida `has_apk` serta `is_official_djp_domain` pada `app/backend/inference.py`.",
            f"- **Rincian Zero-Shot Lintas-Korpus & Ketimpangan Subset Saragih:** Pada `{ext_s['unseen_external_rows']}` pesan eksternal unik, SVM mempertahankan Recall `{_format_pct(ext_s['combined_svm_calibrated']['recall'])}` namun mengalami penurunan presisi (`{_format_pct(ext_s['combined_svm_calibrated']['precision'])}`) dan spesifisitas gabungan (`{_format_pct(ext_s['combined_svm_calibrated']['specificity'])}`, `FP = {ext_s['combined_svm_calibrated']['fp']}`) akibat *domain shift* kosakata SMS normal lintas-periode (2016 vs 2021–2024). Pada subset `Korpus_Umum_Theodorus2021_IEEE` (`n = {theo_svm['n_samples']}`), SVM meraih presisi `{_format_pct(theo_svm['precision'])}` dengan spesifisitas `{_format_pct(theo_svm['specificity'])}` (`FP = {theo_svm['fp']}`); sementara pada subset `Korpus_Umum_Saragih2024` (`n = {saragih_svm['n_samples']}`, `FP = {saragih_svm['fp']}`, `90` penipuan : `4` normal), komposisi kelas sangat timpang sehingga `f1_macro` dan `roc_auc` subset tersebut tidak diinterpretasikan secara terpisah.",
            "- **Skala SHAP & Artefak Anonimisasi Korpus Dasar:** Nilai `LinearExplainer` bekerja pada satuan margin hyperplane sedangkan `TreeExplainer` bekerja pada satuan probabilitas, sehingga perbandingan lintas model mengacu pada peringkat fitur dan `arah_dominan` saat fitur aktif (`x_test > 0`). Munculnya `nama1` (`-1.272`) dan `2016` (`-0.666`) merupakan artefak anonimisasi korpus SMS Rahmi 2016, sedangkan ketahanan terhadap kosakata pajak dibuktikan melalui evaluasi terpisah pada 260 baris korpus pajak seimbang.",
            "",
        ]
    )


def run_all_experiments(save_outputs: bool = True) -> dict[str, Any]:
    """Jalankan seluruh pipeline eksperimen Tahap 1-4 dan simpan artefak evaluasi."""
    t_start = time.perf_counter()
    df_primary, df_extended, df_tax = load_datasets()

    idx_train, idx_test = train_test_split(
        df_primary.index.to_numpy(),
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=df_primary["label"].to_numpy(),
    )

    cv = StratifiedKFold(n_splits=CV_SPLITS, shuffle=True, random_state=RANDOM_STATE)
    folds_train = _precompute_tfidf_folds(
        df_primary.loc[idx_train, "teks_sastrawi"],
        df_primary.loc[idx_train, "label"].to_numpy(),
        cv,
        ngram_range=(1, 2),
        max_features=3000,
    )

    stage1 = _run_stage1_baseline(df_primary, idx_train, idx_test, folds_train)
    stage2_3 = _run_stage2_and_3_tuning_calibration(df_primary, idx_train, idx_test, folds_train)
    df_ablation = _run_ablation_study(
        df_primary,
        idx_train,
        idx_test,
        stage2_3["best_params"]["svm_linear"],
        stage2_3["best_params"]["random_forest"],
    )
    stage4, full_models = _run_stage4_domain_and_cross_corpus(
        df_primary, df_extended, df_tax, idx_train, idx_test, stage2_3
    )
    df_features, df_errors = _build_feature_and_error_tables(
        df_primary, idx_test, stage1, stage2_3
    )
    df_shap = _compute_shap_table(stage2_3, top_n=20)
    counts = {
        "primary_raw_rows": int(df_primary.attrs.get("raw_rows", len(df_primary))),
        "primary_duplicates_removed": int(df_primary.attrs.get("duplicates_removed", 0)),
        "primary_rows": len(df_primary),
        "train_rows": len(idx_train),
        "test_rows": len(idx_test),
        "extended_raw_rows": int(df_extended.attrs.get("raw_rows", len(df_extended))),
        "extended_duplicates_removed": int(df_extended.attrs.get("duplicates_removed", 0)),
        "extended_rows": len(df_extended),
        "tax_rows": len(df_tax),
    }
    df_main_table = _build_main_comparison_table(stage1, stage2_3, stage4, counts)
    runtime_sec = float(time.perf_counter() - t_start)

    summary = {
        "metadata": {
            "random_state": RANDOM_STATE,
            "cv_splits": CV_SPLITS,
            **counts,
            "runtime_seconds": round(runtime_sec, 2),
        },
        "baseline": {
            "svm_linear": stage1["svm_linear"],
            "random_forest": stage1["random_forest"],
        },
        "cv_10fold": {
            "default": stage1["cv_10fold_default"],
            "tuned": stage2_3["cv_10fold_tuned"],
        },
        "tuning": {
            "best_params": stage2_3["best_params"],
            "grid_total_configs": len(stage2_3["grid_df"]),
        },
        "calibration": {
            "svm_linear_uncalibrated": stage2_3["holdout_tuned"]["svm_linear"],
            "svm_calibrated": stage2_3["holdout_tuned"]["svm_calibrated"],
            "random_forest": stage2_3["holdout_tuned"]["random_forest"],
            **stage2_3["holdout_stats"],
            "holdout_proba_svm_calibrated": stage2_3["holdout_arrays"]["proba_svm_calibrated_matrix"].tolist(),
        },
        "ablation": df_ablation.to_dict(orient="records"),
        "tax_subset": stage4["tax_subset"],
        "external_cross_corpus": stage4["external_cross_corpus"],
        "extended_2521": stage4["extended_2521"],
        "shap_top_features": {
            "svm_linear": df_shap[df_shap["model"] == "SVM_Linear_SHAP"].head(10).to_dict(orient="records"),
            "random_forest": df_shap[df_shap["model"] == "Random_Forest_SHAP"].head(10).to_dict(orient="records"),
        },
        "error_analysis_count": len(df_errors),
        "runtime_seconds": round(runtime_sec, 2),
    }

    if save_outputs:
        for sub in ("csv", "json", "gambar", "laporan"):
            os.makedirs(EVALUATION_DIR / sub, exist_ok=True)
        os.makedirs(PROTOTYPE_DIR, exist_ok=True)

        df_main_table.to_csv(EVALUATION_DIR / "csv" / "tabel_komparasi_utama.csv", index=False)
        stage2_3["grid_df"].to_csv(
            EVALUATION_DIR / "csv" / "hasil_gridsearch_10fold.csv", index=False
        )
        df_ablation.to_csv(EVALUATION_DIR / "csv" / "studi_ablatif_fitur.csv", index=False)
        df_features.to_csv(EVALUATION_DIR / "csv" / "fitur_teratas_svm_vs_rf.csv", index=False)
        df_shap.to_csv(EVALUATION_DIR / "csv" / "shap_fitur_teratas_svm_vs_rf.csv", index=False)
        df_errors.to_csv(EVALUATION_DIR / "csv" / "analisis_kesalahan_prediksi.csv", index=False)

        _generate_plots(stage2_3, stage4, df_features, df_shap, EVALUATION_DIR / "gambar")

        report_md = _build_markdown_report(
            stage1, stage2_3, df_ablation, stage4, df_features, df_shap, df_errors, counts, runtime_sec
        )
        (EVALUATION_DIR / "laporan" / "laporan-hasil-eksperimen-komparasi.md").write_text(
            report_md, encoding="utf-8"
        )

        (EVALUATION_DIR / "json" / "ringkasan_eksperimen_lengkap.json").write_text(
            json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
        )

        bundle = {
            **full_models,
            "metadata": {
                "trained_on": "Dataset Gabungan Utama Biner 1164 Baris.csv",
                "n_samples": len(df_primary),
                "deduplicated_on": "teks_sastrawi",
                "preprocessing": "ml.eksperimen_baseline.clean_text",
                "svm_best_params": stage2_3["best_params"]["svm_linear"],
                "rf_best_params": stage2_3["best_params"]["random_forest"],
                "holdout_accuracy_svm": stage2_3["holdout_tuned"]["svm_calibrated"]["accuracy"],
                "holdout_brier_svm_calibrated": stage2_3["holdout_tuned"]["svm_calibrated"]["brier_score"],
                "holdout_accuracy_rf": stage2_3["holdout_tuned"]["random_forest"]["accuracy"],
            },
        }
        joblib.dump(bundle, MODEL_PATH, compress=3)

    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Eksperimen komparasi LinearSVC vs Random Forest.")
    parser.add_argument(
        "--plots-only",
        action="store_true",
        help="Render ulang 6 grafik evaluasi dari CSV/JSON tersimpan tanpa menimpa hasil.",
    )
    args = parser.parse_args()
    if args.plots_only:
        regenerate_plots_from_saved_artifacts()
        print("6 grafik evaluasi berhasil dirender ulang dari artefak tersimpan.")
    else:
        results = run_all_experiments(save_outputs=True)
        print(f"Eksperimen komparasi selesai dalam {results['runtime_seconds']:.2f} detik.")
        print(
            f"Baseline Holdout -> SVM: {results['baseline']['svm_linear']['accuracy']:.4f} | "
            f"RF: {results['baseline']['random_forest']['accuracy']:.4f}"
        )
        print(
            f"Best Params -> SVM: {results['tuning']['best_params']['svm_linear']} | "
            f"RF: {results['tuning']['best_params']['random_forest']}"
        )
        print(
            f"Holdout Final -> SVM Platt Acc: {results['calibration']['svm_calibrated']['accuracy']:.4f} "
            f"(Brier={results['calibration']['svm_calibrated']['brier_score']:.5f}) | "
            f"RF Acc: {results['calibration']['random_forest']['accuracy']:.4f} "
            f"(Brier={results['calibration']['random_forest']['brier_score']:.5f})"
        )
