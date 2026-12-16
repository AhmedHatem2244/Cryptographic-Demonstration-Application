"""
Hybrid Encryption
Security of Information Systems Project

AES-GCM encrypts the message.
RSA-OAEP protects the AES key.
"""

from modern.aes_gcm import decrypt_aes_gcm, encrypt_aes_gcm, generate_aes_key
from modern.rsa import decrypt_rsa, encrypt_rsa


def encrypt_hybrid(message, public_key):
    """Encrypt a message using AES-GCM and protect its key with RSA-OAEP."""
    if not isinstance(message, str):
        raise TypeError("Message must be a string.")
    # Step 1: Generate a random AES-128 key and encrypt the message with it
    aes_key = generate_aes_key()
    nonce_hex, ciphertext_hex = encrypt_aes_gcm(message, aes_key)
    # Step 2: Encrypt the AES key itself using RSA-OAEP
    encrypted_aes_key = encrypt_rsa(aes_key.hex().upper(), public_key)
    return {
        "encrypted_aes_key": encrypted_aes_key,
        "nonce": nonce_hex,
        "ciphertext": ciphertext_hex,
    }


def decrypt_hybrid(encrypted_aes_key, nonce, ciphertext, private_key):
    """Recover the AES key using RSA and decrypt the message using AES-GCM."""
    # Step 1: Decrypt the AES key using RSA-OAEP
    aes_key_hex = decrypt_rsa(encrypted_aes_key, private_key)
    # Step 2: Convert the recovered key back to bytes
    try:
        aes_key = bytes.fromhex(aes_key_hex)
    except ValueError as error:
        raise ValueError("Invalid recovered AES key.") from error
    if len(aes_key) != 16:
        raise ValueError("Recovered AES key must be 16 bytes.")
    # Step 3: Decrypt the message using AES-GCM
    return decrypt_aes_gcm(nonce, ciphertext, aes_key)
