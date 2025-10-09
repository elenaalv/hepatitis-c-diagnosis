#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HCV Diagnosis Pipeline (single-file)
Usage:
  python main_hcv.py --csv /mnt/data/hepatitisC.csv --outdir /mnt/data/out_hcv
"""
import argparse, json
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import (accuracy_score, balanced_accuracy_score, f1_score, precision_score, recall_score, roc_auc_score, classification_report)
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline
import joblib

def load_and_clean(path):
    df = pd.read_csv(path)
    for c in list(df.columns):
        if c.lower().startswith("unnamed"):
            df = df.drop(columns=[c])
    return df

def normalize_category(s: pd.Series) -> pd.Series:
    s = s.astype(str).str.lower()
    out = []
    for x in s:
        if "donor" in x: out.append("Donor")
        elif "hepatitis" in x: out.append("Hepatitis")
        elif "fibrosis" in x: out.append("Fibrosis")
        elif "cirrhosis" in x: out.append("Cirrhosis")
        else: out.append("Hepatitis")
    return pd.Series(out, index=s.index)

def split_features(df, target="Category"):
    X = df.drop(columns=[target])
    num = X.select_dtypes(include=[np.number]).columns.tolist()
    cat = X.select_dtypes(exclude=[np.number]).columns.tolist()
    return X, num, cat

def build_preprocessor(num, cat):
    num_pipe = Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())])
    cat_pipe = Pipeline([("imp", SimpleImputer(strategy="most_frequent")), ("ohe", OneHotEncoder(handle_unknown="ignore"))])
    return ColumnTransformer([("num", num_pipe, num), ("cat", cat_pipe, cat)])

def eval_binary(pipe, Xtr, Xte, ytr, yte):
    pipe.fit(Xtr, ytr)
    proba = pipe.predict_proba(Xte)[:,1]
    pred = (proba>=0.5).astype(int)
    return {
        "accuracy": float(accuracy_score(yte, pred)),
        "precision": float(precision_score(yte, pred, zero_division=0)),
        "recall": float(recall_score(yte, pred, zero_division=0)),
        "f1": float(f1_score(yte, pred, zero_division=0)),
        "roc_auc": float(roc_auc_score(yte, proba)),
        "report": classification_report(yte, pred, digits=3)
    }

def eval_multiclass(pipe, Xtr, Xte, ytr, yte):
    pipe.fit(Xtr, ytr)
    pred = pipe.predict(Xte)
    return {
        "accuracy": float(accuracy_score(yte, pred)),
        "balanced_accuracy": float(balanced_accuracy_score(yte, pred)),
        "f1_macro": float(f1_score(yte, pred, average="macro")),
        "report": classification_report(yte, pred, digits=3)
    }

def cv_scores(pipe, X, y, binary):
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scs = {"accuracy": cross_val_score(pipe, X, y, cv=cv, scoring="accuracy", n_jobs=-1).mean()}
    sc = "f1" if binary else "f1_macro"
    scs[sc] = cross_val_score(pipe, X, y, cv=cv, scoring=sc, n_jobs=-1).mean()
    return {f"cv_{k}_mean": float(v) for k,v in scs.items()}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args()
    out = Path(args.outdir); out.mkdir(parents=True, exist_ok=True)

    df = load_and_clean(args.csv)
    y_multi = normalize_category(df["Category"])
    y_bin = (y_multi!="Donor").astype(int)
    X, num, cat = split_features(df)
    pre = build_preprocessor(num, cat)

    Xtr_b, Xte_b, ytr_b, yte_b = train_test_split(X, y_bin, test_size=0.2, stratify=y_bin, random_state=42)
    Xtr_m, Xte_m, ytr_m, yte_m = train_test_split(X, y_multi, test_size=0.2, stratify=y_multi, random_state=42)

    models = {
        "LogReg": LogisticRegression(max_iter=1000),
        "RandomForest": RandomForestClassifier(n_estimators=250, random_state=42),
        "SVM": SVC(kernel="rbf", probability=True, random_state=42),
    }

    results = {"binary": {}, "multiclass": {}}

    # Binary with SMOTE
    for name, clf in models.items():
        pipe_b = ImbPipeline([("pre", pre), ("smote", SMOTE(random_state=42)), ("clf", clf)])
        results["binary"][name] = {"cv": cv_scores(pipe_b, X, y_bin, True), "test": eval_binary(pipe_b, Xtr_b, Xte_b, ytr_b, yte_b)}
        joblib.dump(pipe_b, out/f"binary_{name}.joblib")

    # Multiclass
    for name, clf in models.items():
        pipe_m = Pipeline([("pre", pre), ("clf", clf)])
        results["multiclass"][name] = {"cv": cv_scores(pipe_m, X, y_multi, False), "test": eval_multiclass(pipe_m, Xtr_m, Xte_m, ytr_m, yte_m)}
        joblib.dump(pipe_m, out/f"multiclass_{name}.joblib")

    with open(out/"results_summary.json","w",encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    rows = []
    for task in results:
        for m, content in results[task].items():
            row = {"task": task, "model": m}
            row.update(content["cv"])
            for k,v in content["test"].items():
                if k!="report": row[f"test_{k}"]=v
            rows.append(row)
    pd.DataFrame(rows).to_csv(out/"results_table.csv", index=False)

    for task in results:
        for m, content in results[task].items():
            with open(out/f"{task}_{m}_classification_report.txt", "w", encoding="utf-8") as f:
                f.write(content["test"]["report"])

    print("[OK] Artefactos en:", str(out))

if __name__ == "__main__":
    main()
