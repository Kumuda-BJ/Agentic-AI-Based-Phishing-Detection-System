
import os
import json
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
)

from ml_features import extract_url_features, FEATURE_COLUMNS

DATA_FILE = "url_features_extracted1.csv"
MODEL_DIR = "models"


def main():
    df = pd.read_csv(DATA_FILE)
    df = df.dropna(subset=["URL", "ClassLabel"]).copy()
    df["URL"] = df["URL"].astype(str).str.strip()
    df["ClassLabel"] = pd.to_numeric(
        df["ClassLabel"], errors="coerce"
    )
    df = df.dropna(subset=["ClassLabel"])

    # LegitPhish: 0 = phishing, 1 = legitimate
    df = df[df["ClassLabel"].isin([0, 1])]
    df = df.drop_duplicates(subset=["URL"]).copy()

    X = pd.DataFrame(
        [extract_url_features(url) for url in df["URL"]],
        columns=FEATURE_COLUMNS
    )
    y = df["ClassLabel"].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("\nHELD-OUT TEST RESULTS")
    print(f"Unique URLs: {len(df)}")
    print(f"Accuracy:  {accuracy_score(y_test, predictions):.4f}")
    print(f"Precision: {precision_score(y_test, predictions, pos_label=0):.4f}")
    print(f"Recall:    {recall_score(y_test, predictions, pos_label=0):.4f}")
    print(f"F1-score:  {f1_score(y_test, predictions, pos_label=0):.4f}")

    print("\nClassification report (0=Phishing, 1=Legitimate):")
    print(classification_report(
        y_test, predictions,
        labels=[0, 1],
        target_names=["Phishing", "Legitimate"],
        zero_division=0
    ))
    print("Confusion matrix (rows=actual, columns=predicted):")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))

    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(model, os.path.join(MODEL_DIR, "phishing_model.joblib"))

    metadata = {
        "feature_columns": FEATURE_COLUMNS,
        "phishing_label": 0,
        "legitimate_label": 1,
        "threshold": 0.5,
        "random_state": 42,
        "feature_method": "ml_features.extract_url_features"
    }

    with open(
        os.path.join(MODEL_DIR, "model_metadata.json"),
        "w", encoding="utf-8"
    ) as file:
        json.dump(metadata, file, indent=4)

    print("\nModel and metadata saved in the models folder.")


if __name__ == "__main__":
    main()
