import hashlib


def hash_message(message):
    """Generate a SHA-256 hash of a message."""

    if not isinstance(message, str):
        raise TypeError("Message must be a string.")

    message_bytes = message.encode("utf-8")

    hash_object = hashlib.sha256(message_bytes)

    return hash_object.hexdigest().upper()