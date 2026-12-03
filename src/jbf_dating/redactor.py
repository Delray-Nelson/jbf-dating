"""Fail-closed redaction helpers for JBF Dating."""

SENSITIVE_KEYS = ("password", "secret", "token", "api_key", "ssn", "email", "phone", "authorization", "session")


class RedactionError(ValueError):
    """Raised when sensitive fields cannot be safely redacted."""


def redact_payload(payload: dict) -> dict:
    """Return a copy of payload with sensitive keys masked; fail closed if unredacted."""
    if not isinstance(payload, dict):
        raise RedactionError("Payload must be a dictionary")

    sanitized: dict = {}
    for key, value in payload.items():
        lowered = str(key).lower()
        if any(marker in lowered for marker in SENSITIVE_KEYS):
            if value is None:
                raise RedactionError(f"Cannot safely redact null sensitive field: {key}")
            sanitized[key] = "[REDACTED]"
        else:
            sanitized[key] = value
    return sanitized
