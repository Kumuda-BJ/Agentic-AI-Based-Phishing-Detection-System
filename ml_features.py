
import math
import re
from collections import Counter
from urllib.parse import urlparse


POPULAR_TLDS = {
    "com", "org", "net", "edu", "gov", "in", "uk",
    "de", "io", "co", "au", "ca", "us", "info"
}

SUSPICIOUS_EXTENSIONS = {
    ".exe", ".scr", ".zip", ".apk", ".bat", ".js"
}

FEATURE_COLUMNS = [
    "url_length",
    "has_ip_address",
    "dot_count",
    "https_flag",
    "url_entropy",
    "token_count",
    "subdomain_count",
    "query_param_count",
    "tld_length",
    "path_length",
    "has_hyphen_in_domain",
    "number_of_digits",
    "tld_popularity",
    "suspicious_file_extension",
    "domain_name_length",
    "percentage_numeric_chars",
]


def extract_url_features(url):
    original = str(url).strip()
    normalized = (
        original if "://" in original else "http://" + original
    )

    parsed = urlparse(normalized)
    host = (parsed.hostname or "").lower()
    path = parsed.path or ""
    query = parsed.query or ""

    parts = host.split(".") if host else []
    tld = parts[-1] if len(parts) > 1 else ""

    try:
        import ipaddress
        ipaddress.ip_address(host)
        has_ip = 1
    except ValueError:
        has_ip = 0

    counts = Counter(original)
    length = max(len(original), 1)

    entropy = -sum(
        (count / length) * math.log2(count / length)
        for count in counts.values()
    )

    digits = sum(char.isdigit() for char in original)
    tokens = [
        token for token in re.split(r"[^a-zA-Z0-9]+", original)
        if token
    ]

    # Count hostname labels before the final two labels.
    # This is a heuristic and can be imperfect for some country-code domains.
    subdomain_count = max(len(parts) - 2, 0)

    path_lower = path.lower()
    suspicious_extension = int(
        any(path_lower.endswith(ext) for ext in SUSPICIOUS_EXTENSIONS)
    )

    return {
        "url_length": len(original),
        "has_ip_address": has_ip,
        "dot_count": original.count("."),
        "https_flag": int(parsed.scheme.lower() == "https"),
        "url_entropy": entropy,
        "token_count": len(tokens),
        "subdomain_count": subdomain_count,
        "query_param_count": len(query.split("&")) if query else 0,
        "tld_length": len(tld),
        "path_length": len(path),
        "has_hyphen_in_domain": int("-" in host),
        "number_of_digits": digits,
        "tld_popularity": int(tld in POPULAR_TLDS),
        "suspicious_file_extension": suspicious_extension,
        "domain_name_length": len(host),
        "percentage_numeric_chars": digits / length * 100,
    }
