"""Turns a URL string into numbers the model can learn from."""
import ipaddress
import re
from urllib.parse import urlsplit

KEYWORDS = ["login", "signin", "verify", "secure", "account", "update",
            "confirm", "bank", "paypal", "password", "webscr"]


def clean_url(url):
    """Remove the scheme and 'www.' so all URLs are compared the same way."""
    url = url.strip()
    url = re.sub(r"^[a-z][a-z0-9+.-]*://", "", url, flags=re.I)
    url = re.sub(r"^www\.", "", url, flags=re.I)
    return url.rstrip("/")  # "site.com/" and "site.com" are the same


def get_host(url):
    """Return only the domain part, e.g. 'mail.google.com'."""
    try:
        return urlsplit("//" + clean_url(url)).hostname or ""
    except ValueError:  # badly formed URL
        return ""


def is_ip(host):
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False


def is_valid_url(url):
    """Accept only web addresses: a real-looking domain or IP, no spaces."""
    url = url.strip()
    if not url or any(c.isspace() for c in url):
        return False
    if re.match(r"(?!https?://)([a-z][a-z0-9+.-]*://|mailto:|javascript:|data:)", url, re.I):
        return False  # ftp://, mailto: and so on
    try:
        parts = urlsplit("//" + clean_url(url))
        parts.port  # raises ValueError if the port is not valid
    except ValueError:
        return False
    host = parts.hostname or ""
    if is_ip(host):
        return True
    labels = host.rstrip(".").split(".")
    return (len(labels) >= 2
            and all(re.fullmatch(r"[\w-]{1,63}", part) for part in labels)
            and re.fullmatch(r"[^\W\d_]{2,}|xn--[\w-]+", labels[-1]) is not None)


def extract_features(url):
    text = clean_url(url)
    host = get_host(url)
    ip = is_ip(host)
    return {
        "url_length": len(text),
        "num_dots": text.count("."),
        "num_hyphens": text.count("-"),
        "has_at": int("@" in text),
        "has_ip": int(ip),
        # Simple rule: labels before 'name.com' (not exact for '.co.uk')
        "num_subdomains": 0 if ip else max(host.count(".") - 1, 0),
        "num_keywords": sum(word in text.lower() for word in KEYWORDS),
        "num_digits": sum(c.isdigit() for c in text),
        "num_slashes": text.count("/"),
    }
