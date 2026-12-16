import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def generate_aes_key():
    """Generate a secure 128-bit AES key."""
    return AESGCM.generate_key(bit_length=128)


def _validate_key(key):
    if not isinstance(key, bytes) or len(key) != 16:
        raise ValueError("AES-128 key must be exactly 16 bytes.")


def encrypt_aes_gcm(message, key):
    """Encrypt a message using AES-128-GCM."""
    if not isinstance(message, str):
        raise TypeError("Message must be a string.")
    _validate_key(key)
    nonce = os.urandom(12)  # Fresh 12-byte nonce for every message
    ciphertext = AESGCM(key).encrypt(nonce, message.encode("utf-8"), None)
    return nonce.hex().upper(), ciphertext.hex().upper()


def decrypt_aes_gcm(nonce_hex, ciphertext_hex, key):
    """Decrypt and authenticate an AES-128-GCM message."""
    _validate_key(key)
    try:
        nonce = bytes.fromhex(nonce_hex)
        ciphertext = bytes.fromhex(ciphertext_hex)
        if len(nonce) != 12:
            raise ValueError("Nonce must be 12 bytes.")
        plaintext = AESGCM(key).decrypt(nonce, ciphertext, None)
        return plaintext.decode("utf-8")
    except Exception as error:
        raise ValueError(
            "Decryption failed: wrong key or modified data."
        ) from error
