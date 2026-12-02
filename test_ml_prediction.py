
from predict_ml import predict_url

url = input("Enter a URL to analyze: ").strip()

try:
    result = predict_url(url)

    print("\nML prediction:", result["prediction"])
    print(
        "Model phishing score:",
        f'{result["phishing_probability"] * 100:.2f}%'
    )
    print("\nExtracted features:")
    for feature, value in result["features"].items():
        print(f"{feature}: {value}")

except Exception as error:
    print("Prediction error:", error)
