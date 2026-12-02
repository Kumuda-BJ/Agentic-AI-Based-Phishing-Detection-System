
import json
import joblib

model = joblib.load("models/phishing_model.joblib")

with open(
    "models/model_metadata.json",
    "r",
    encoding="utf-8"
) as file:
    metadata = json.load(file)

print("Model loaded successfully!")
print("\nExpected features:")
for i, feature in enumerate(metadata["feature_columns"], start=1):
    print(f"{i}. {feature}")

print("\nPhishing label:", metadata["phishing_label"])
print("Legitimate label:", metadata["legitimate_label"])
print("Number of features:", len(metadata["feature_columns"]))
