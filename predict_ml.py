
import json
import joblib
import pandas as pd

from ml_features import extract_url_features, FEATURE_COLUMNS

MODEL_PATH = "models/phishing_model.joblib"
METADATA_PATH = "models/model_metadata.json"

model = joblib.load(MODEL_PATH)

with open(METADATA_PATH, "r", encoding="utf-8") as file:
    metadata = json.load(file)


def predict_url(url):
    values = extract_url_features(url)

    X = pd.DataFrame(
        [[values[column] for column in FEATURE_COLUMNS]],
        columns=FEATURE_COLUMNS
    )

    probabilities = model.predict_proba(X)[0]
    classes = [int(label) for label in model.classes_]

    phishing_index = classes.index(0)
    predicted_label = classes[probabilities.argmax()]

    return {
        "prediction": (
            "Likely Phishing"
            if predicted_label == 0
            else "Likely Legitimate"
        ),
        "phishing_probability": float(
            probabilities[phishing_index]
        ),
        "features": values,
    }
