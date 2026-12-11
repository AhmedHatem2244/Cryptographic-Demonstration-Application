
# -*- coding: utf-8 -*-
"""
DES - Manual Implementation
Based on the instructor's implementation.
Extended to support text encryption and decryption.
"""

import secrets


# ==========================================
# DES TABLES
# ==========================================

IP = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7
]

FP = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9, 49, 17, 57, 25
]

E = [
    32, 1, 2, 3, 4, 5,
    4, 5, 6, 7, 8, 9,
    8, 9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32, 1
]

P = [
    16, 7, 20, 21, 29, 12, 28, 17,
    1, 15, 23, 26, 5, 18, 31, 10,
    2, 8, 24, 14, 32, 27, 3, 9,
    19, 13, 30, 6, 22, 11, 4, 25
]

PC1 = [
    57, 49, 41, 33, 25, 17, 9,
    1, 58, 50, 42, 34, 26, 18,
    10, 2, 59, 51, 43, 35, 27,
    19, 11, 3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
    7, 62, 54, 46, 38, 30, 22,
    14, 6, 61, 53, 45, 37, 29,
    21, 13, 5, 28, 20, 12, 4
]

PC2 = [
    14, 17, 11, 24, 1, 5,
    3, 28, 15, 6, 21, 10,
    23, 19, 12, 4, 26, 8,
    16, 7, 27, 20, 13, 2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32
]

SHIFTS = [
    1, 1, 2, 2, 2, 2, 2, 2,
    1, 2, 2, 2, 2, 2, 2, 1
]


# ==========================================
# S-BOXES
# ==========================================

SBOXES = [
    [
        [14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
        [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
        [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
        [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13]
    ],
    [
        [15,1,8,14,6,11,3,4,9,7,2,13,12,0,5,10],
        [3,13,4,7,15,2,8,14,12,0,1,10,6,9,11,5],
        [0,14,7,11,10,4,13,1,5,8,12,6,9,3,2,15],
        [13,8,10,1,3,15,4,2,11,6,7,12,0,5,14,9]
    ],
    [
        [10,0,9,14,6,3,15,5,1,13,12,7,11,4,2,8],
        [13,7,0,9,3,4,6,10,2,8,5,14,12,11,15,1],
        [13,6,4,9,8,15,3,0,11,1,2,12,5,10,14,7],
        [1,10,13,0,6,9,8,7,4,15,14,3,11,5,2,12]
    ],
    [
        [7,13,14,3,0,6,9,10,1,2,8,5,11,12,4,15],
        [13,8,11,5,6,15,0,3,4,7,2,12,1,10,14,9],
        [10,6,9,0,12,11,7,13,15,1,3,14,5,2,8,4],
        [3,15,0,6,10,1,13,8,9,4,5,11,12,7,2,14]
    ],
    [
        [2,12,4,1,7,10,11,6,8,5,3,15,13,0,14,9],
        [14,11,2,12,4,7,13,1,5,0,15,10,3,9,8,6],
        [4,2,1,11,10,13,7,8,15,9,12,5,6,3,0,14],
        [11,8,12,7,1,14,2,13,6,15,0,9,10,4,5,3]
    ],
    [
        [12,1,10,15,9,2,6,8,0,13,3,4,14,7,5,11],
        [10,15,4,2,7,12,9,5,6,1,13,14,0,11,3,8],
        [9,14,15,5,2,8,12,3,7,0,4,10,1,13,11,6],
        [4,3,2,12,9,5,15,10,11,14,1,7,6,0,8,13]
    ],
    [
        [4,11,2,14,15,0,8,13,3,12,9,7,5,10,6,1],
        [13,0,11,7,4,9,1,10,14,3,5,12,2,15,8,6],
        [1,4,11,13,12,3,7,14,10,15,6,8,0,5,9,2],
        [6,11,13,8,1,4,10,7,9,5,0,15,14,2,3,12]
    ],
    [
        [13,2,8,4,6,15,11,1,10,9,3,14,5,0,12,7],
        [1,15,13,8,10,3,7,4,12,5,6,11,0,14,9,2],
        [7,11,4,1,9,12,14,2,0,6,10,13,15,3,5,8],
        [2,1,14,7,4,10,8,13,15,12,9,0,3,5,6,11]
    ]
]


# ==========================================
# DES CORE FUNCTIONS
# ==========================================

def permute(value, table, input_size):
    result = 0

    for position in table:
        result = (
            (result << 1) |
            ((value >> (input_size - position)) & 1)
        )

    return result


def left_rotate(value, shifts, width=28):
    shifts %= width
    mask = (1 << width) - 1

    return (
        ((value << shifts) |
         (value >> (width - shifts))) & mask
    )


def generate_round_keys(key):
    key56 = permute(key, PC1, 64)

    C = key56 >> 28
    D = key56 & ((1 << 28) - 1)

    round_keys = []

    for shift in SHIFTS:
        C = left_rotate(C, shift)
        D = left_rotate(D, shift)

        combined = (C << 28) | D

        subkey = permute(combined, PC2, 56)

        round_keys.append(subkey)

    return round_keys


def feistel_function(R, subkey):
    expanded = permute(R, E, 32)

    mixed = expanded ^ subkey

    substituted = 0

    for i in range(8):

        shift = 42 - 6 * i

        six_bits = (mixed >> shift) & 0b111111

        row = (
            ((six_bits & 0b100000) >> 4) |
            (six_bits & 1)
        )

        column = (six_bits >> 1) & 0b1111

        four_bit = SBOXES[i][row][column]

        substituted = (
            (substituted << 4) | four_bit
        )

    return permute(substituted, P, 32)


def des_block(block, round_keys):
    block = permute(block, IP, 64)

    L = block >> 32
    R = block & 0xFFFFFFFF

    for subkey in round_keys:
        L, R = R, L ^ feistel_function(R, subkey)

    preoutput = (R << 32) | L

    return permute(preoutput, FP, 64)


def des_encrypt_block(plaintext, key):
    round_keys = generate_round_keys(key)

    return des_block(plaintext, round_keys)


def des_decrypt_block(ciphertext, key):
    round_keys = generate_round_keys(key)

    return des_block(ciphertext, round_keys[::-1])


# ==========================================
# TEXT ENCRYPTION HELPERS
# ==========================================

def validate_text_key(key):

    if not isinstance(key, str):
        raise ValueError("Key must be a string.")

    key_bytes = key.encode("utf-8")

    if len(key_bytes) != 8:
        raise ValueError("DES key must be exactly 8 bytes.")

    return int.from_bytes(key_bytes, "big")


def xor_blocks(block1, block2):
    return bytes(a ^ b for a, b in zip(block1, block2))


# ==========================================
# DES TEXT ENCRYPTION (CBC MODE)
# ==========================================

def encrypt_des(message, key):

    if not isinstance(message, str):
        raise ValueError("Message must be a string.")

    des_key = validate_text_key(key)

    plaintext = message.encode("utf-8")

    # PKCS7 Padding
    padding_length = 8 - (len(plaintext) % 8)

    plaintext += bytes([padding_length]) * padding_length

    # Random Initialization Vector
    iv = secrets.token_bytes(8)

    previous_block = iv

    ciphertext = b""

    for i in range(0, len(plaintext), 8):

        block = plaintext[i:i + 8]

        mixed_block = xor_blocks(block, previous_block)

        block_int = int.from_bytes(mixed_block, "big")

        encrypted_int = des_encrypt_block(block_int, des_key)

        encrypted_block = encrypted_int.to_bytes(8, "big")

        ciphertext += encrypted_block

        previous_block = encrypted_block

    return (iv + ciphertext).hex().upper()


# ==========================================
# DES TEXT DECRYPTION (CBC MODE)
# ==========================================

def decrypt_des(ciphertext, key):

    des_key = validate_text_key(key)

    if not isinstance(ciphertext, str):
        raise ValueError("Ciphertext must be a string.")

    try:

        encrypted_data = bytes.fromhex(ciphertext)

        if len(encrypted_data) < 16:
            raise ValueError("Invalid ciphertext.")

        if len(encrypted_data) % 8 != 0:
            raise ValueError("Invalid ciphertext length.")

        # Extract IV
        iv = encrypted_data[:8]

        encrypted_message = encrypted_data[8:]

        previous_block = iv

        plaintext = b""

        for i in range(0, len(encrypted_message), 8):

            block = encrypted_message[i:i + 8]

            block_int = int.from_bytes(block, "big")

            decrypted_int = des_decrypt_block(
                block_int, des_key
            )

            decrypted_block = decrypted_int.to_bytes(8, "big")

            original_block = xor_blocks(
                decrypted_block, previous_block
            )

            plaintext += original_block

            previous_block = block

        # Remove PKCS7 Padding
        padding_length = plaintext[-1]

        if padding_length < 1 or padding_length > 8:
            raise ValueError("Invalid padding.")

        if plaintext[-padding_length:] != bytes([padding_length]) * padding_length:
            raise ValueError("Invalid padding.")

        plaintext = plaintext[:-padding_length]

        return plaintext.decode("utf-8")

    except (ValueError, UnicodeDecodeError) as error:

        raise ValueError(
            "Decryption failed. Check the key or ciphertext."
        ) from error
