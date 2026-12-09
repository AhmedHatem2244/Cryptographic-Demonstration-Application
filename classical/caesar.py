
"""
Caesar Cipher Module
Security of Information Systems Project

Features:
- Encryption
- Decryption
- Positive and negative keys
- Preserves uppercase and lowercase
- Preserves spaces, numbers and punctuation
- Input validation
"""


def validate_text(text):
    """Check that the message is a string."""

    if not isinstance(text, str):
        raise TypeError("Message must be a string.")

    return text


def validate_key(key):
    """Check that the key is a valid integer."""

    if isinstance(key, bool) or not isinstance(key, int):
        raise TypeError("Key must be an integer.")

    return key % 26


def shift_character(char, shift):
    """Shift one English alphabet character."""

    if 'A' <= char <= 'Z':
        return chr((ord(char) - ord('A') + shift) % 26 + ord('A'))

    elif 'a' <= char <= 'z':
        return chr((ord(char) - ord('a') + shift) % 26 + ord('a'))

    return char


def encrypt_caesar(plaintext, key):
    """Encrypt a message using Caesar Cipher."""

    plaintext = validate_text(plaintext)
    shift = validate_key(key)

    ciphertext = ""

    for char in plaintext:
        ciphertext += shift_character(char, shift)

    return ciphertext


def decrypt_caesar(ciphertext, key):
    """Decrypt a Caesar Cipher message."""

    ciphertext = validate_text(ciphertext)
    shift = validate_key(key)

    plaintext = ""

    for char in ciphertext:
        plaintext += shift_character(char, -shift)

    return plaintext
