
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os


# ==========================================
# GENERATE AES-128 KEY
# ==========================================

def generate_aes_key():
    """Generate a secure 128-bit AES key."""

    return AESGCM.generate_key(bit_length=128)


# ==========================================
# AES-GCM ENCRYPTION
# ==========================================

def encrypt_aes_gcm(message, key):
    """Encrypt a message using AES-128-GCM."""

    if not isinstance(message, str):
        raise TypeError("Message must be a string.")

    if not isinstance(key, bytes) or len(key) != 16:
        raise ValueError("AES-128 key must be exactly 16 bytes.")

    aes = AESGCM(key)

    # Generate a fresh 12-byte nonce
    nonce = os.urandom(12)

    # Encrypt message and generate authentication tag
    ciphertext = aes.encrypt(
        nonce,
        message.encode("utf-8"),
        None
    )

    return nonce.hex().upper(), ciphertext.hex().upper()


# ==========================================
# AES-GCM DECRYPTION
# ==========================================

def decrypt_aes_gcm(nonce_hex, ciphertext_hex, key):
    """Decrypt and authenticate an AES-128-GCM message."""

    if not isinstance(key, bytes) or len(key) != 16:
        raise ValueError("AES-128 key must be exactly 16 bytes.")

    try:

        nonce = bytes.fromhex(nonce_hex)
        ciphertext = bytes.fromhex(ciphertext_hex)

        if len(nonce) != 12:
            raise ValueError("Nonce must be 12 bytes.")

        aes = AESGCM(key)

        plaintext = aes.decrypt(
            nonce,
            ciphertext,
            None
        )

        return plaintext.decode("utf-8")

    except Exception as error:

        raise ValueError(
            "Decryption failed: wrong key or modified data."
        ) from error
