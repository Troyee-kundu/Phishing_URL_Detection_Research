
"""
Day 03: URL Feature Extraction
Research: AI-Based Phishing URL Detection

Author: Independent Research Learner
Purpose: Extract basic features from URLs
"""

# Sample URLs for testing
urls = [
    "https://www.google.com",
    "http://secure-login.example.com",
    "https://example.com/verify-account",
    "http://192.0.2.10/login",
    "https://example.org/update-password"
]


def analyze_url(url):
    """
    Extract basic features from a given URL.
    """

    features = {
        "URL Length": len(url),
        "Number of Dots": url.count("."),
        "Number of Hyphens": url.count("-"),
        "Number of Slashes": url.count("/"),
        "Contains HTTPS": url.startswith("https://"),
        "Contains Login": "login" in url.lower(),
        "Contains Verify": "verify" in url.lower(),
        "Contains Password": "password" in url.lower()
    }

    return features


def main():

    print("DAY 03: URL FEATURE EXTRACTION")
    print("=" * 40)

    for url in urls:

        print("\nURL:", url)
        print("-" * 40)

        features = analyze_url(url)

        for feature, value in features.items():
            print(feature + ":", value)


if __name__ == "__main__":
    main()
