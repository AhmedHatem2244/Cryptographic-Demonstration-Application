
ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"


def validate_key(key):
    if not isinstance(key, str):
        raise TypeError("Key must be a string.")

    key = key.upper()

    if not any("A" <= char <= "Z" for char in key):
        raise ValueError("Key must contain English letters.")

    return key


def normalize_text(message):
    if not isinstance(message, str):
        raise TypeError("Message must be a string.")

    text = ""

    for char in message.upper():
        if "A" <= char <= "Z":
            text += "I" if char == "J" else char

    return text


def create_matrix(key):
    key = validate_key(key)

    key_letters = ""

    for char in key + ALPHABET:
        if "A" <= char <= "Z":
            if char == "J":
                char = "I"

            if char not in key_letters:
                key_letters += char

    matrix = []

    for i in range(0, 25, 5):
        matrix.append(list(key_letters[i : i+5]))

    return matrix


def prepare_text(message):
    text = normalize_text(message)

    pairs = []
    i = 0

    while i < len(text):
        first = text[i]

        if i + 1 >= len(text) or first == text[i + 1]:
            second = "Q" if first == "X" else "X"
            i += 1
        else:
            second = text[i + 1]
            i += 2

        pairs.append(first + second)

    return pairs


def find_position(matrix, letter):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == letter:
                return row, col

    raise ValueError("Letter not found in matrix.")


def transform_pairs(pairs, matrix, direction):
    result = ""

    for pair in pairs:
        first = pair[0]
        second = pair[1]

        row1, col1 = find_position(matrix, first)
        row2, col2 = find_position(matrix, second)

        if row1 == row2:
            result += matrix[row1][(col1 + direction) % 5]
            result += matrix[row2][(col2 + direction) % 5]

        elif col1 == col2:
            result += matrix[(row1 + direction) % 5][col1]
            result += matrix[(row2 + direction) % 5][col2]

        else:
            result += matrix[row1][col2]
            result += matrix[row2][col1]

    return result


def encrypt_playfair(message, key):
    matrix = create_matrix(key)
    pairs = prepare_text(message)

    return transform_pairs(pairs, matrix, 1)


def decrypt_playfair(message, key):
    matrix = create_matrix(key)
    text = normalize_text(message)

    if len(text) % 2 != 0:
        raise ValueError("Ciphertext must contain an even number of letters.")

    pairs = []

    for i in range(0, len(text), 2):
        pairs.append(text[i:i + 2])

    return transform_pairs(pairs, matrix, -1)
