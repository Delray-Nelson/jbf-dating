import pytest

from jbf_dating.redactor import RedactionError, redact_payload


def test_redact_payload_masks_sensitive_fields():
    raw = {"handle": "banter_fox", "email": "synthetic@example.test", "prompt": "Tell me a joke"}
    cleaned = redact_payload(raw)
    assert cleaned["handle"] == "banter_fox"
    assert cleaned["prompt"] == "Tell me a joke"
    assert cleaned["email"] == "[REDACTED]"


def test_redact_payload_fails_closed_on_null_sensitive_field():
    with pytest.raises(RedactionError):
        redact_payload({"api_key": None})
