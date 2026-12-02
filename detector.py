
from urllib.parse import urlparse
import ipaddress
import re


SUSPICIOUS_KEYWORDS = [
    "login", "verify", "update", "secure", "account",
    "password", "banking", "confirm", "wallet", "signin"
]


def analyze_url(url):
    """Analyze URL characteristics and calculate a heuristic risk score."""

    original_url = url.strip()
    candidate = original_url

    if not re.match(r"^https?://", candidate, re.IGNORECASE):
        candidate = "http://" + candidate

    try:
        parsed = urlparse(candidate)
        hostname = parsed.hostname

        if not hostname or "." not in hostname:
            return {
                "status": "Invalid URL",
                "risk_score": 0,
                "reasons": ["Please enter a valid domain name."]
            }

        reasons = []
        score = 0

        # Feature 1: URL length
        if len(original_url) > 75:
            score += 15
            reasons.append("Unusually long URL.")
        elif len(original_url) > 54:
            score += 8
            reasons.append("Moderately long URL.")

        # Feature 2: Suspicious words
        found_words = [
            word for word in SUSPICIOUS_KEYWORDS
            if word in original_url.lower()
        ]
        if found_words:
            score += min(25, 10 + 5 * (len(found_words) - 1))
            reasons.append(
                "Suspicious keywords: " + ", ".join(found_words)
            )

        # Feature 3: HTTPS
        if parsed.scheme.lower() != "https":
            score += 10
            reasons.append("URL does not use HTTPS.")

        # Feature 4: IP address instead of domain name
        try:
            ipaddress.ip_address(hostname)
            score += 25
            reasons.append("URL uses an IP address as its host.")
        except ValueError:
            pass

        # Feature 5: '@' symbol
        if "@" in parsed.netloc:
            score += 20
            reasons.append("URL contains an @ symbol.")

        # Feature 6: Excessive subdomains
        if len(hostname.split(".")) > 3:
            score += 10
            reasons.append("URL contains multiple subdomain levels.")

        # Feature 7: Hyphens in hostname
        if hostname.count("-") >= 2:
            score += 10
            reasons.append("Hostname contains multiple hyphens.")

        # Feature 8: URL shortening services
        shorteners = [
            "bit.ly", "tinyurl.com", "t.co", "is.gd",
            "cutt.ly", "rebrand.ly"
        ]
        if hostname.lower() in shorteners:
            score += 20
            reasons.append("URL uses a known shortening service.")

        score = min(score, 100)

        if score >= 50:
            status = "Likely Phishing"
        elif score >= 25:
            status = "Suspicious"
        else:
            status = "Likely Legitimate"

        if not reasons:
            reasons.append("No configured suspicious URL indicators detected.")

        return {
            "status": status,
            "risk_score": score,
            "reasons": reasons
        }

    except (ValueError, UnicodeError):
        return {
            "status": "Invalid URL",
            "risk_score": 0,
            "reasons": ["The URL could not be parsed."]
        }
