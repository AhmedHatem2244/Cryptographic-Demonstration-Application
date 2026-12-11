
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def validate_key(key):

    if not isinstance(key, str):
        raise ValueError("Key must be a string.")

    key = key.upper()

    if len(key) != 26:
        raise ValueError("Key must contain exactly 26 letters.")

    if not key.isalpha() or not key.isascii():
        raise ValueError("Key must contain English letters only.")

    if len(set(key)) != 26:
        raise ValueError("Key must not contain repeated letters.")

    return key


def encrypt_monoalphabetic(message, key):

    key = validate_key(key)

    encryption_map = {}

    for i in range(26):
        encryption_map[ALPHABET[i]] = key[i]

    result = ""

    for char in message:

        if char.upper() in ALPHABET:
            encrypted_char = encryption_map[char.upper()]

            if char.islower():
                result += encrypted_char.lower()
            else:
                result += encrypted_char

        else:
            result += char

    return result


def decrypt_monoalphabetic(message, key):

    key = validate_key(key)

    decryption_map = {}

    for i in range(26):
        decryption_map[key[i]] = ALPHABET[i]

    result = ""

    for char in message:

        if char.upper() in ALPHABET:
            decrypted_char = decryption_map[char.upper()]

            if char.islower():
                result += decrypted_char.lower()
            else:
                result += decrypted_char

        else:
            result += char

    return result
