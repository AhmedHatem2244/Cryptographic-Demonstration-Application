
import unittest

from modern.hybrid import encrypt_hybrid, decrypt_hybrid
from modern.rsa import generate_rsa_keys


class TestHybridEncryption(unittest.TestCase):

    def setUp(self):
        self.private_key, self.public_key = generate_rsa_keys()

    def test_basic_encryption_decryption(self):
        message = "HELLO WORLD"

        encrypted = encrypt_hybrid(message, self.public_key)

        decrypted = decrypt_hybrid(
            encrypted["encrypted_aes_key"],
            encrypted["nonce"],
            encrypted["ciphertext"],
            self.private_key
        )

        self.assertEqual(decrypted, message)

    def test_empty_message(self):
        message = ""

        encrypted = encrypt_hybrid(message, self.public_key)

        decrypted = decrypt_hybrid(
            encrypted["encrypted_aes_key"],
            encrypted["nonce"],
            encrypted["ciphertext"],
            self.private_key
        )

        self.assertEqual(decrypted, message)

    def test_wrong_private_key(self):
        message = "HELLO WORLD"

        encrypted = encrypt_hybrid(message, self.public_key)

        wrong_private_key, _ = generate_rsa_keys()

        with self.assertRaises(ValueError):
            decrypt_hybrid(
                encrypted["encrypted_aes_key"],
                encrypted["nonce"],
                encrypted["ciphertext"],
                wrong_private_key
            )

    def test_modified_ciphertext(self):
        message = "HELLO WORLD"

        encrypted = encrypt_hybrid(message, self.public_key)

        modified_ciphertext = (
            encrypted["ciphertext"][:-2] + "00"
        )

        with self.assertRaises(ValueError):
            decrypt_hybrid(
                encrypted["encrypted_aes_key"],
                encrypted["nonce"],
                modified_ciphertext,
                self.private_key
            )


if __name__ == "__main__":
    unittest.main()
