"""
Project: AI-Based Phishing URL Detection
Day: 02
Task: Basic URL Feature Testing
Purpose: Extract simple URL characteristics.
"""

# Sample URLs for educational testing
urls = [
    "https://www.example.com/login",
    "http://example.com/login",
    "https://google.com",
    "http://secure-login.example.net",
    "https://example.org/account",
    "https://shop.example.com/products",
    "http://192.0.2.10/login",
    "https://example.com/verify-account",
    "http://example.net/update-password",
    "https://www.example.edu"
]


def analyze_url(url):
    """Extract basic characteristics from a URL."""

    features = {
        "URL": url,
        "URL Length": len(url),
        "HTTPS": url.startswith("https://"),
        "Number of Dots": url.count("."),
        "Number of Slashes": url.count("/"),
        "Contains @": "@" in url,
        "Contains Hyphen": "-" in url,
        "IP-style Prefix": (
            url.startswith("http://192.") or
            url.startswith("https://192.")
        )
    }

    return features


def main():
    print("=" * 50)
    print("PHISHING URL DETECTION - DAY 02")
    print("=" * 50)

    for url in urls:
        result = analyze_url(url)

        print("\n" + "-" * 50)

        for feature, value in result.items():
            print(f"{feature}: {value}")


if __name__ == "__main__":
    main()
