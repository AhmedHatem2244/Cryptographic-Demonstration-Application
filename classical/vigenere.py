
def validate_inputs(message, key):
    if not isinstance(message, str):
        raise TypeError("Message must be a string.")

    if not isinstance(key, str):
        raise TypeError("Key must be a string.")

    key = key.upper()

    if len(key) == 0:
        raise ValueError("Key cannot be empty.")

    for char in key:
        if char < "A" or char > "Z":
            raise ValueError("Key must contain English letters only.")

    return message, key


def encrypt_vigenere(message, key):
    message, key = validate_inputs(message, key)

    result = ""
    key_index = 0

    for char in message:

        if "A" <= char <= "Z":
            base = ord("A")

        elif "a" <= char <= "z":
            base = ord("a")

        else:
            result += char
            continue

        message_number = ord(char) - base

        key_char = key[key_index % len(key)]
        key_number = ord(key_char) - ord("A")

        encrypted_number = (message_number + key_number) % 26

        encrypted_char = chr(encrypted_number + base)

        result += encrypted_char

        key_index += 1

    return result


def decrypt_vigenere(message, key):
    message, key = validate_inputs(message, key)

    result = ""
    key_index = 0

    for char in message:

        if "A" <= char <= "Z":
            base = ord("A")

        elif "a" <= char <= "z":
            base = ord("a")

        else:
            result += char
            continue

        message_number = ord(char) - base

        key_char = key[key_index % len(key)]
        key_number = ord(key_char) - ord("A")

        decrypted_number = (message_number - key_number) % 26

        decrypted_char = chr(decrypted_number + base)

        result += decrypted_char

        key_index += 1

    return result
