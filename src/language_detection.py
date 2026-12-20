"""Conservative script-based language detection."""
from .preprocessing import contains_telugu

ROMAN_TELUGU_TOKENS = {
    "undi", "undi.", "lo", "ki", "ga", "cheyandi", "ayyindi",
    "vasta", "jarugutundi", "pampandi", "avuthundi", "nenu",
}


def detect_language(text: str) -> str:
    text = str(text)
    telugu = contains_telugu(text)
    latin = any("a" <= ch.lower() <= "z" for ch in text)
    roman_telugu = bool(ROMAN_TELUGU_TOKENS & set(text.lower().split()))
    if (telugu or roman_telugu) and latin:
        return "telugu_english_code_mixed"
    if telugu or roman_telugu:
        return "telugu"
    if latin:
        return "english"
    return "other"
