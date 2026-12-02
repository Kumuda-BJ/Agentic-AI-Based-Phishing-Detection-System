
from detector import analyze_url


test_cases = [
    {
        "url": "https://example.com",
        "description": "Baseline domain"
    },
    {
        "url": "http://secure-login-example.com",
        "description": "Suspicious keywords and HTTP"
    },
    {
        "url": "http://192.0.2.1/login",
        "description": "IP address and login keyword"
    },
    {
        "url": "https://www.wikipedia.org",
        "description": "Known legitimate website"
    },
    {
        "url": "http://account-verify-example.com",
        "description": "Account verification keywords"
    }
]


print("=" * 60)
print("PHISHING URL DETECTOR - TEST REPORT")
print("=" * 60)

for test in test_cases:
    result = analyze_url(test["url"])

    print("\nURL:", test["url"])
    print("Test:", test["description"])
    print("Assessment:", result["status"])
    print("Risk score:", str(result["risk_score"]) + "/100")
    print("Reasons:")

    for reason in result["reasons"]:
        print(" -", reason)

print("\nTesting completed.")
