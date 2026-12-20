"""Lightweight multilingual preprocessing."""
import re
import unicodedata

URL_RE = re.compile(r"https?://\S+|www\.\S+", re.I)
WHITESPACE_RE = re.compile(r"\s+")

TELUGU_RE = re.compile(r"[\u0C00-\u0C7F]")


def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", str(text))
    text = URL_RE.sub(" URL ", text)
    text = re.sub(r"[^\w\s\u0C00-\u0C7F@₹]", " ", text, flags=re.UNICODE)
    return WHITESPACE_RE.sub(" ", text).strip()


def contains_telugu(text: str) -> bool:
    return bool(TELUGU_RE.search(str(text)))

