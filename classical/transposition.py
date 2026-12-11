
def validate_key(key):
    if not isinstance(key, int):
        raise ValueError("Key must be an integer.")

    if key < 2:
        raise ValueError("Key must be at least 2.")

    return key


def encrypt_rail_fence(message, key):
    key = validate_key(key)

    rails = [""] * key

    row = 0
    direction = 1

    for char in message:
        rails[row] += char

        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1

        row += direction

    return "".join(rails)


def decrypt_rail_fence(ciphertext, key):
    key = validate_key(key)

    if not ciphertext:
        return ""

    # Find the rail pattern used during encryption
    pattern = []
    row = 0
    direction = 1

    for char in ciphertext:
        pattern.append(row)

        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1

        row += direction

    # Count how many characters belong to each rail
    rail_counts = [0] * key

    for rail in pattern:
        rail_counts[rail] += 1

    # Divide ciphertext into the original rails
    rails = []
    position = 0

    for count in rail_counts:
        rails.append(list(ciphertext[position:position + count]))
        position += count

    # Read the rails following the original zigzag pattern
    rail_positions = [0] * key
    result = ""

    for rail in pattern:
        result += rails[rail][rail_positions[rail]]
        rail_positions[rail] += 1

    return result
