
"""
Hybrid Encryption
Security of Information Systems Project

AES-GCM encrypts the message.
RSA-OAEP protects the AES key.
"""

from modern.aes_gcm import (
    generate_aes_key,
    encrypt_aes_gcm,
    decrypt_aes_gcm
)

from modern.rsa import (
    encrypt_rsa,
    decrypt_rsa
)


# ==========================================
# HYBRID ENCRYPTION
# ==========================================

def encrypt_hybrid(message, public_key):
    """Encrypt a message using AES-GCM and protect its key with RSA-OAEP."""

    if not isinstance(message, str):
        raise TypeError("Message must be a string.")

    # Step 1: Generate AES-128 key
    aes_key = generate_aes_key()

    # Step 2: Encrypt message using AES-GCM
    nonce_hex, ciphertext_hex = encrypt_aes_gcm(
        message,
        aes_key
    )

    # Step 3: Convert AES key to hexadecimal string
    aes_key_hex = aes_key.hex().upper()

    # Step 4: Encrypt AES key using RSA-OAEP
    encrypted_aes_key = encrypt_rsa(
        aes_key_hex,
        public_key
    )

    return {
        "encrypted_aes_key": encrypted_aes_key,
        "nonce": nonce_hex,
        "ciphertext": ciphertext_hex
    }


# ==========================================
# HYBRID DECRYPTION
# ==========================================

def decrypt_hybrid(encrypted_aes_key, nonce, ciphertext, private_key):
    """Recover the AES key using RSA and decrypt the message using AES-GCM."""

    # Step 1: Decrypt AES key using RSA-OAEP
    aes_key_hex = decrypt_rsa(
        encrypted_aes_key,
        private_key
    )

    # Step 2: Convert recovered key back to bytes
    try:
        aes_key = bytes.fromhex(aes_key_hex)
    except ValueError as error:
        raise ValueError("Invalid recovered AES key.") from error

    if len(aes_key) != 16:
        raise ValueError("Recovered AES key must be 16 bytes.")

    # Step 3: Decrypt message using AES-GCM
    plaintext = decrypt_aes_gcm(
        nonce,
        ciphertext,
        aes_key
    )

    return plaintext
