
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def validate_key(key):
    if not isinstance(key, str):
        raise TypeError("Key must be a string.")

    key = key.upper()

    if len(key) != 26 or set(key) != set(ALPHABET):
        raise ValueError("Key must contain 26 unique English letters.")

    return key


def transform_message(message, source, target):
    mapping = dict(zip(source, target))
    result = ""

    for char in message:
        if char.upper() in mapping:
            new_char = mapping[char.upper()]
            if char.islower():
                result += new_char.lower()
            else:
                result += new_char
        else:
            result += char

    return result


def encrypt_monoalphabetic(message, key):
    key = validate_key(key)
    return transform_message(message, ALPHABET, key)


def decrypt_monoalphabetic(message, key):
    key = validate_key(key)
    return transform_message(message, key, ALPHABET)
