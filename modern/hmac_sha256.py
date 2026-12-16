import hashlib
import hmac


def generate_hmac(message, key):
    """Generate an HMAC using SHA-256."""
    if not isinstance(message, str):
        raise TypeError("Message must be a string.")
    if not isinstance(key, bytes):
        raise TypeError("HMAC key must be bytes.")
    if len(key) == 0:
        raise ValueError("HMAC key cannot be empty.")
    digest = hmac.new(key, message.encode("utf-8"), hashlib.sha256)
    return digest.hexdigest().upper()


def verify_hmac(message, key, received_hmac):
    """Verify an HMAC using constant-time comparison."""
    if not isinstance(received_hmac, str):
        raise TypeError("HMAC must be a string.")
    expected_hmac = generate_hmac(message, key)
    return hmac.compare_digest(expected_hmac, received_hmac.upper())
