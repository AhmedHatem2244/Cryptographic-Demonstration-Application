
import unittest

from modern.des import (
    encrypt_des,
    decrypt_des,
    des_encrypt_block,
    des_decrypt_block
)


class TestDESCipher(unittest.TestCase):

    def test_standard_des_example(self):

        key = int("133457799BBCDFF1", 16)
        plaintext = int("0123456789ABCDEF", 16)

        ciphertext = des_encrypt_block(plaintext, key)

        self.assertEqual(
            ciphertext,
            int("85E813540F0AB405", 16)
        )

        decrypted = des_decrypt_block(ciphertext, key)

        self.assertEqual(decrypted, plaintext)

    def test_encryption_and_decryption(self):

        message = "HELLO WORLD"
        key = "12345678"

        ciphertext = encrypt_des(message, key)

        result = decrypt_des(ciphertext, key)

        self.assertEqual(result, message)

    def test_second_example(self):

        message = "Ahmed 34d43#9A"
        key = "ABCDEFGH"

        ciphertext = encrypt_des(message, key)

        result = decrypt_des(ciphertext, key)

        self.assertEqual(result, message)

    def test_empty_message(self):

        message = ""
        key = "12345678"

        ciphertext = encrypt_des(message, key)

        result = decrypt_des(ciphertext, key)

        self.assertEqual(result, message)

    def test_invalid_key_length(self):

        with self.assertRaises(ValueError):
            encrypt_des("HELLO", "123")

    def test_invalid_key_type(self):

        with self.assertRaises(ValueError):
            encrypt_des("HELLO", 12345678)

    def test_invalid_ciphertext(self):

        with self.assertRaises(ValueError):
            decrypt_des("INVALID", "12345678")


if __name__ == "__main__":
    unittest.main()
