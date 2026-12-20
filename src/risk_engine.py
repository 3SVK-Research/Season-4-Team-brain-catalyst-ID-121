"""Privacy-conscious local risk classification."""
import joblib
import numpy as np
from pathlib import Path

from .language_detection import detect_language
from .preprocessing import normalize_text
from .explainability import suspicious_indicators


def load_model(path: Path):
    return joblib.load(path)


def predict(model, text: str) -> dict:
    cleaned = normalize_text(text)
    if not cleaned:
        raise ValueError("Message cannot be empty")
    probabilities = np.asarray(model.predict_proba([cleaned])[0])
    classes = list(model.classes_)
    index = int(probabilities.argmax())
    label = classes[index]
    language = detect_language(text)
    indicators = suspicious_indicators(text)
    return {
        "label": label,
        "confidence": float(probabilities[index]),
        "probabilities": {str(c): float(p) for c, p in zip(classes, probabilities)},
        "language": language,
        "indicators": indicators,
        "disclaimer": "Decision support only; not proof of fraud.",
    }
