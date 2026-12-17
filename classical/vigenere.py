from itertools import cycle


def validate_key(key):
    if not isinstance(key, str):
        raise ValueError("Key must be a string.")
    key = key.upper()
    if not key or not key.isascii() or not key.isalpha():
        raise ValueError("Key must contain English letters only.")
    return key


def _vigenere(message, key, direction):
    if not isinstance(message, str):
        raise TypeError("Message must be a string.")
    shifts = cycle([ord(k) - ord("A") for k in validate_key(key)])
    result = []
    for char in message:
        if char.isascii() and char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            shift = direction * next(shifts)
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)


def encrypt_vigenere(plaintext, key):
    return _vigenere(plaintext, key, 1)


def decrypt_vigenere(ciphertext, key):
    return _vigenere(ciphertext, key, -1)
