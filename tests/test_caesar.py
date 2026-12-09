
import unittest

from classical.caesar import (
    encrypt_caesar,
    decrypt_caesar
)


class TestCaesarCipher(unittest.TestCase):

    def test_basic_encryption(self):
        self.assertEqual(
            encrypt_caesar("HELLO", 3),
            "KHOOR"
        )

    def test_basic_decryption(self):
        self.assertEqual(
            decrypt_caesar("KHOOR", 3),
            "HELLO"
        )

    def test_lowercase(self):
        self.assertEqual(
            encrypt_caesar("hello", 3),
            "khoor"
        )

    def test_spaces_and_symbols(self):
        self.assertEqual(
            encrypt_caesar("Hello World!", 3),
            "Khoor Zruog!"
        )

    def test_numbers(self):
        self.assertEqual(
            encrypt_caesar("Hello123", 3),
            "Khoor123"
        )

    def test_zero_key(self):
        self.assertEqual(
            encrypt_caesar("HELLO", 0),
            "HELLO"
        )

    def test_large_key(self):
        self.assertEqual(
            encrypt_caesar("HELLO", 29),
            "KHOOR"
        )

    def test_negative_key(self):
        self.assertEqual(
            encrypt_caesar("HELLO", -3),
            "EBIIL"
        )

    def test_empty_message(self):
        self.assertEqual(
            encrypt_caesar("", 3),
            ""
        )

    def test_decryption_restores_original(self):
        message = "Hello World! 123"
        encrypted = encrypt_caesar(message, 7)

        self.assertEqual(
            decrypt_caesar(encrypted, 7),
            message
        )

    def test_invalid_message(self):
        with self.assertRaises(TypeError):
            encrypt_caesar(123, 3)

    def test_invalid_key(self):
        with self.assertRaises(TypeError):
            encrypt_caesar("HELLO", "three")

    def test_boolean_key(self):
        with self.assertRaises(TypeError):
            encrypt_caesar("HELLO", True)


if __name__ == "__main__":
    unittest.main()
