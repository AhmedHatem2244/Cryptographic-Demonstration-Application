def validate_key(key):
    if isinstance(key, bool) or not isinstance(key, int):
        raise TypeError("Key must be an integer.")
    if key < 2:
        raise ValueError("Key must be at least 2.")
    return key


def create_pattern(length, key):
    pattern = []
    row = 0
    direction = 1

    for _ in range(length):
        pattern.append(row)

        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1

        row += direction

    return pattern


def encrypt_rail_fence(message, key):
    key = validate_key(key)

    if not isinstance(message, str):
        raise TypeError("Message must be a string.")

    rails = [""] * key
    pattern = create_pattern(len(message), key)

    for char, row in zip(message, pattern):
        rails[row] += char

    return "".join(rails)


def decrypt_rail_fence(ciphertext, key):
    key = validate_key(key)

    if not isinstance(ciphertext, str):
        raise TypeError("Ciphertext must be a string.")

    if not ciphertext:
        return ""

    pattern = create_pattern(len(ciphertext), key)

    rail_counts = [0] * key
    for row in pattern:
        rail_counts[row] += 1

    rails = []
    position = 0

    for count in rail_counts:
        rails.append(ciphertext[position:position + count])
        position += count

    rail_positions = [0] * key
    result = ""

    for row in pattern:
        result += rails[row][rail_positions[row]]
        rail_positions[row] += 1

    return result
