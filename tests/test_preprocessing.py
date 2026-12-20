from src.preprocessing import normalize_text
from src.language_detection import detect_language


def test_normalize_replaces_url():
    assert "URL" in normalize_text("visit https://example.com now")


def test_language_detection():
    assert detect_language("Hello") == "english"
    assert detect_language("నమస్కారం") == "telugu"
    assert detect_language("Meeting 3 PM ki") == "telugu_english_code_mixed"
