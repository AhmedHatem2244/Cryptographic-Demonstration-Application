ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"


def clean_text(text):
    return "".join("I" if c == "J" else c for c in text.upper() if "A" <= c <= "Z")


def create_matrix(key):
    key_letters = clean_text(key)
    if not key_letters:
        raise ValueError("Key must contain English letters.")

    letters = list(dict.fromkeys(key_letters + ALPHABET))
    return [letters[i:i + 5] for i in range(0, 25, 5)]


def prepare_text(message):
    text = clean_text(message)
    pairs = []
    i = 0

    while i < len(text):
        first = text[i]
        if i + 1 == len(text) or first == text[i + 1]:
            filler = "Q" if first == "X" else "X"
            pairs.append(first + filler)
            i += 1
        else:
            pairs.append(first + text[i + 1])
            i += 2

    return pairs


def _process_pairs(matrix, pairs, shift):
    pos = {matrix[r][c]: (r, c) for r in range(5) for c in range(5)}
    result = []

    for a, b in pairs:
        r1, c1 = pos[a]
        r2, c2 = pos[b]

        if r1 == r2:
            result.append(matrix[r1][(c1 + shift) % 5] + matrix[r2][(c2 + shift) % 5])
        elif c1 == c2:
            result.append(matrix[(r1 + shift) % 5][c1] + matrix[(r2 + shift) % 5][c2])
        else:
            result.append(matrix[r1][c2] + matrix[r2][c1])

    return "".join(result)


def encrypt_playfair(message, key):
    return _process_pairs(create_matrix(key), prepare_text(message), 1)


def decrypt_playfair(message, key):
    matrix = create_matrix(key)
    text = clean_text(message)
    if len(text) % 2 != 0:
        raise ValueError("Ciphertext must contain an even number of letters.")

    pairs = [text[i:i + 2] for i in range(0, len(text), 2)]
    return _process_pairs(matrix, pairs, -1)
