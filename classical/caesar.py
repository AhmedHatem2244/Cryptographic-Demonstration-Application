
def validate_inputs(text, key):
    if not isinstance(text, str):
        raise TypeError("Message must be a string.")
    if isinstance(key, bool) or not isinstance(key, int):
        raise TypeError("Key must be an integer.")
    return text, key % 26


def shift_character(char, shift):
    if char.isupper():
        start = ord('A')
    elif char.islower():
        start = ord('a')
    else:
        return char

    return chr((ord(char) - start + shift) % 26 + start)


def encrypt_caesar(plaintext, key):
    plaintext, key = validate_inputs(plaintext, key)
    result = ""

    for char in plaintext:
        result += shift_character(char, key)

    return result


def decrypt_caesar(ciphertext, key):
    ciphertext, key = validate_inputs(ciphertext, key)
    result = ""

    for char in ciphertext:
        result += shift_character(char, -key)

    return result
