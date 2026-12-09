
ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"


def create_matrix(key):
    key = key.upper()

    # Keep English letters only
    key_letters = ""

    for char in key:
        if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            if char == "J":
                char = "I"

            if char not in key_letters:
                key_letters += char

    if key_letters == "":
        raise ValueError("Key must contain English letters.")

    # Add the remaining alphabet letters
    for char in ALPHABET:
        if char not in key_letters:
            key_letters += char

    # Create a 5x5 matrix
    matrix = []

    for i in range(0, 25, 5):
        row = list(key_letters[i:i + 5])
        matrix.append(row)

    return matrix


def prepare_text(message):
    # Keep English letters only and convert to uppercase
    text = ""

    for char in message.upper():
        if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            if char == "J":
                char = "I"

            text += char

    # Split text into pairs
    pairs = []
    i = 0

    while i < len(text):
        first = text[i]

        if i + 1 >= len(text):
            filler = "Q" if first == "X" else "X"
            pairs.append(first + filler)
            i += 1

        else:
            second = text[i + 1]

            if first == second:
                filler = "Q" if first == "X" else "X"
                pairs.append(first + filler)
                i += 1
            else:
                pairs.append(first + second)
                i += 2

    return pairs


def find_position(matrix, letter):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == letter:
                return row, col

    raise ValueError("Letter not found in matrix.")


def encrypt_playfair(message, key):
    matrix = create_matrix(key)
    pairs = prepare_text(message)

    result = ""

    for pair in pairs:
        first = pair[0]
        second = pair[1]

        row1, col1 = find_position(matrix, first)
        row2, col2 = find_position(matrix, second)

        # Same row: move right
        if row1 == row2:
            result += matrix[row1][(col1 + 1) % 5]
            result += matrix[row2][(col2 + 1) % 5]

        # Same column: move down
        elif col1 == col2:
            result += matrix[(row1 + 1) % 5][col1]
            result += matrix[(row2 + 1) % 5][col2]

        # Rectangle rule
        else:
            result += matrix[row1][col2]
            result += matrix[row2][col1]

    return result


def decrypt_playfair(message, key):
    matrix = create_matrix(key)

    # Keep English letters only
    text = ""

    for char in message.upper():
        if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            if char == "J":
                char = "I"

            text += char

    if len(text) % 2 != 0:
        raise ValueError("Ciphertext must contain an even number of letters.")

    result = ""

    for i in range(0, len(text), 2):
        first = text[i]
        second = text[i + 1]

        row1, col1 = find_position(matrix, first)
        row2, col2 = find_position(matrix, second)

        # Same row: move left
        if row1 == row2:
            result += matrix[row1][(col1 - 1) % 5]
            result += matrix[row2][(col2 - 1) % 5]

        # Same column: move up
        elif col1 == col2:
            result += matrix[(row1 - 1) % 5][col1]
            result += matrix[(row2 - 1) % 5][col2]

        # Rectangle rule
        else:
            result += matrix[row1][col2]
            result += matrix[row2][col1]

    return result
