import pytest
from src.risk_engine import predict


class FakeModel:
    classes_ = ["legitimate", "scam"]

    def predict_proba(self, _):
        return [[0.2, 0.8]]


def test_predict_shape():
    result = predict(FakeModel(), "urgent OTP required")
    assert result["label"] == "scam"
    assert 0 <= result["confidence"] <= 1
    assert "urgency" in result["indicators"]


def test_empty_message_rejected():
    with pytest.raises(ValueError):
        predict(FakeModel(), "   ")
