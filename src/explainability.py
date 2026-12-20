"""Heuristic explanations for a local risk prediction."""
import re

INDICATOR_PATTERNS = {
    "urgency": r"\b(urgent|now|today|immediately|వెంటనే)\b",
    "credential_request": r"\b(otp|pin|password|bank details|OTP|కోడ్)\b",
    "payment_request": r"\b(pay|fee|money|charge|చెల్లించ)\b",
    "link_request": r"\b(link|click|l?ink)\b",
    "impersonation": r"\b(bank|police|manager|support|official)\b",
}


def suspicious_indicators(text: str) -> list[str]:
    found = []
    for name, pattern in INDICATOR_PATTERNS.items():
        if re.search(pattern, str(text), flags=re.I):
            found.append(name)
    return found


def safety_guidance(label: str, indicators: list[str]) -> list[str]:
    guidance = [
        "Do not share OTPs, PINs, passwords, or financial details.",
        "Verify requests using a known official channel.",
        "Do not open unexpected links or install unknown apps.",
    ]
    if label == "legitimate" and not indicators:
        guidance.append("This result is only a model estimate, not confirmation.")
    return guidance
