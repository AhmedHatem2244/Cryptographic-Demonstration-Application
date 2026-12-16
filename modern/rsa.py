"""
RSA Encryption and Decryption
Security of Information Systems Project

Features:
- RSA Key Generation
- RSA-OAEP Encryption
- RSA-OAEP Decryption
- SHA-256
- Positive input validation
- Handles invalid ciphertext and wrong keys
"""

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.asymmetric.rsa import (
    RSAPrivateKey,
    RSAPublicKey,
)

# OAEP padding with SHA-256, shared by encryption and decryption.
OAEP_SHA256 = padding.OAEP(
    mgf=padding.MGF1(algorithm=hashes.SHA256()),
    algorithm=hashes.SHA256(),
    label=None,
)


def generate_rsa_keys(key_size=2048):
    """Generate RSA public and private keys."""
    if isinstance(key_size, bool) or not isinstance(key_size, int):
        raise TypeError("Key size must be an integer.")
    if key_size < 2048 or key_size % 256 != 0:
        raise ValueError(
            "RSA key size must be at least 2048 bits "
            "and a multiple of 256."
        )
    private_key = rsa.generate_private_key(
        public_exponent=65537, key_size=key_size
    )
    return private_key, private_key.public_key()


def validate_message(message):
    if not isinstance(message, str):
        raise TypeError("Message must be a string.")
    return message


def validate_public_key(public_key):
    if not isinstance(public_key, RSAPublicKey):
        raise TypeError("A valid RSA public key is required.")
    return public_key


def validate_private_key(private_key):
    if not isinstance(private_key, RSAPrivateKey):
        raise TypeError("A valid RSA private key is required.")
    return private_key


def encrypt_rsa(message, public_key):
    """Encrypt a message using RSA-OAEP and SHA-256."""
    message = validate_message(message)
    public_key = validate_public_key(public_key)
    plaintext = message.encode("utf-8")
    # Maximum message size for OAEP with SHA-256
    max_length = public_key.key_size // 8 - 2 * hashes.SHA256().digest_size - 2
    if len(plaintext) > max_length:
        raise ValueError(
            f"Message is too long. Maximum is {max_length} bytes. "
            "Use hybrid encryption for large messages."
        )
    ciphertext = public_key.encrypt(plaintext, OAEP_SHA256)
    return ciphertext.hex().upper()


def decrypt_rsa(ciphertext_hex, private_key):
    """Decrypt RSA-OAEP ciphertext."""
    private_key = validate_private_key(private_key)
    if not isinstance(ciphertext_hex, str):
        raise TypeError("Ciphertext must be a hexadecimal string.")
    if not ciphertext_hex:
        raise ValueError("Ciphertext cannot be empty.")
    try:
        ciphertext = bytes.fromhex(ciphertext_hex)
    except ValueError as error:
        raise ValueError(
            "Ciphertext must contain valid hexadecimal characters."
        ) from error
    if len(ciphertext) != private_key.key_size // 8:
        raise ValueError("Invalid ciphertext length for this RSA key.")
    try:
        plaintext = private_key.decrypt(ciphertext, OAEP_SHA256)
        return plaintext.decode("utf-8")
    except (ValueError, TypeError) as error:
        raise ValueError(
            "Decryption failed. Check the private key or ciphertext."
        ) from error
