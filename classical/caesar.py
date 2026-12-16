from string import ascii_lowercase, ascii_uppercase


def _validate_key(key):
    if isinstance(key, bool) or not isinstance(key, int):
        raise TypeError("Key must be an integer.")
    return key % 26


def encrypt_caesar(plaintext, key):
    if not isinstance(plaintext, str):
        raise TypeError("Message must be a string.")
    shift = _validate_key(key)
    shifted = ascii_uppercase[shift:] + ascii_uppercase[:shift]
    shifted += ascii_lowercase[shift:] + ascii_lowercase[:shift]
    table = str.maketrans(ascii_uppercase + ascii_lowercase, shifted)
    return plaintext.translate(table)


def decrypt_caesar(ciphertext, key):
    _validate_key(key)
    return encrypt_caesar(ciphertext, -key)
