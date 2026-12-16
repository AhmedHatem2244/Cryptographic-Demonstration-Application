from string import ascii_uppercase as ALPHABET


def validate_key(key):
    if not isinstance(key, str):
        raise ValueError("Key must be a string.")

    key = key.upper()
    if len(key) != 26 or set(key) != set(ALPHABET):
        raise ValueError("Key must contain 26 unique English letters.")

    return key


def encrypt_monoalphabetic(message, key):
    key = validate_key(key)
    table = str.maketrans(ALPHABET + ALPHABET.lower(), key + key.lower())
    return message.translate(table)


def decrypt_monoalphabetic(message, key):
    key = validate_key(key)
    table = str.maketrans(key + key.lower(), ALPHABET + ALPHABET.lower())
    return message.translate(table)
