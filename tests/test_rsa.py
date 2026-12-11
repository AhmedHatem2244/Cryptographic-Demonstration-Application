
import unittest

from cryptography.hazmat.primitives.asymmetric.rsa import (
    RSAPrivateKey,
    RSAPublicKey,
)

from modern.rsa import (
    generate_rsa_keys,
    encrypt_rsa,
    decrypt_rsa,
)


class TestRSACipher(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        # Generate keys for testing
        cls.private_key, cls.public_key = generate_rsa_keys()

        cls.wrong_private_key, cls.wrong_public_key = (
            generate_rsa_keys()
        )

    def test_key_generation(self):

        self.assertIsInstance(
            self.private_key,
            RSAPrivateKey
        )

        self.assertIsInstance(
            self.public_key,
            RSAPublicKey
        )

        self.assertEqual(
            self.private_key.key_size,
            2048
        )

    def test_basic_encryption_and_decryption(self):

        message = "HELLO WORLD"

        ciphertext = encrypt_rsa(
            message,
            self.public_key
        )

        recovered = decrypt_rsa(
            ciphertext,
            self.private_key
        )

        self.assertIsInstance(ciphertext, str)

        self.assertEqual(recovered, message)

    def test_second_example(self):

        message = "Ahmed 34d43#9A"

        ciphertext = encrypt_rsa(
            message,
            self.public_key
        )

        recovered = decrypt_rsa(
            ciphertext,
            self.private_key
        )

        self.assertEqual(recovered, message)

    def test_empty_message(self):

        message = ""

        ciphertext = encrypt_rsa(
            message,
            self.public_key
        )

        recovered = decrypt_rsa(
            ciphertext,
            self.private_key
        )

        self.assertEqual(recovered, message)

    def test_wrong_private_key(self):

        ciphertext = encrypt_rsa(
            "HELLO",
            self.public_key
        )

        with self.assertRaises(ValueError):

            decrypt_rsa(
                ciphertext,
                self.wrong_private_key
            )

    def test_invalid_message_type(self):

        with self.assertRaises(TypeError):

            encrypt_rsa(
                123,
                self.public_key
            )

    def test_invalid_public_key_type(self):

        with self.assertRaises(TypeError):

            encrypt_rsa(
                "HELLO",
                "not-a-public-key"
            )

    def test_invalid_private_key_type(self):

        with self.assertRaises(TypeError):

            decrypt_rsa(
                "ABCD",
                "not-a-private-key"
            )

    def test_invalid_ciphertext_hex(self):

        with self.assertRaises(ValueError):

            decrypt_rsa(
                "NOT-HEX",
                self.private_key
            )

    def test_empty_ciphertext(self):

        with self.assertRaises(ValueError):

            decrypt_rsa(
                "",
                self.private_key
            )

    def test_invalid_ciphertext_length(self):

        with self.assertRaises(ValueError):

            decrypt_rsa(
                "ABCD",
                self.private_key
            )

    def test_message_too_long(self):

        # Maximum message size is 190 bytes
        # for RSA-2048 with OAEP and SHA-256.

        long_message = "A" * 191

        with self.assertRaises(ValueError):

            encrypt_rsa(
                long_message,
                self.public_key
            )

    def test_invalid_key_size_type(self):

        with self.assertRaises(TypeError):

            generate_rsa_keys("2048")

    def test_invalid_key_size_value(self):

        with self.assertRaises(ValueError):

            generate_rsa_keys(1024)


if __name__ == "__main__":
    unittest.main()
