from string import ascii_lowercase, ascii_uppercase


def encrypt_caesar(plaintext, key):
    if not isinstance(plaintext, str):
        raise TypeError("Message must be a string.")
    if isinstance(key, bool) or not isinstance(key, int):
        raise TypeError("Key must be an integer.")

    shift = key % 26
    shifted_upper = ascii_uppercase[shift:] + ascii_uppercase[:shift]
    shifted_lower = ascii_lowercase[shift:] + ascii_lowercase[:shift]

    table = str.maketrans(
        ascii_uppercase + ascii_lowercase,
        shifted_upper + shifted_lower,
    )
    return plaintext.translate(table)


def decrypt_caesar(ciphertext, key):
    if isinstance(key, bool) or not isinstance(key, int):
        raise TypeError("Key must be an integer.")
    return encrypt_caesar(ciphertext, -key)
