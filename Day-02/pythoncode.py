
# =====================================
# DAY 2: URL TESTING PRACTICE
# Research: Phishing URL Detection
# =====================================

# 1. Our sample URLs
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

# 2. Test each URL
for url in urls:

    print("\n-----------------------------")
    print("URL:", url)

    # URL length
    print("URL Length:", len(url))

    # HTTPS check
    print("Starts with HTTPS:", url.startswith("https://"))

    # Count dots
    print("Number of dots:", url.count("."))

    # Count slashes
    print("Number of slashes:", url.count("/"))

    # Check for @ symbol
    print("Contains @:", "@" in url)

    # Check for hyphen
    print("Contains hyphen:", "-" in url)

    # Check for IP-like prefix
    print("Contains IP-style address:",
          url.startswith("http://192.") or
          url.startswith("https://192."))
