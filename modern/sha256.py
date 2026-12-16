import hashlib


def hash_message(message):
    """Generate a SHA-256 hash of a message."""
    if not isinstance(message, str):
        raise TypeError("Message must be a string.")
    return hashlib.sha256(message.encode("utf-8")).hexdigest().upper()
