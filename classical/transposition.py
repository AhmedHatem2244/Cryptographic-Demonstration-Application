from collections import Counter


def validate_key(key):
    if not isinstance(key, int):
        raise ValueError("Key must be an integer.")
    if key < 2:
        raise ValueError("Key must be at least 2.")
    return key


def _rail_pattern(length, key):
    """Yield the rail index for each position in the zigzag pattern."""
    row, direction = 0, 1
    for _ in range(length):
        yield row
        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1
        row += direction


def encrypt_rail_fence(message, key):
    key = validate_key(key)
    rails = [""] * key
    for char, row in zip(message, _rail_pattern(len(message), key)):
        rails[row] += char
    return "".join(rails)


def decrypt_rail_fence(ciphertext, key):
    key = validate_key(key)
    pattern = list(_rail_pattern(len(ciphertext), key))
    # Split the ciphertext back into rails, in rail order. Counter keeps
    # first-seen order, and the pattern always visits rails 0, 1, 2, ...
    rails, position = [], 0
    for count in Counter(pattern).values():
        rails.append(iter(ciphertext[position:position + count]))
        position += count
    rails += [iter("")] * (key - len(rails))
    return "".join(next(rails[row]) for row in pattern)
