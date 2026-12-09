
import unittest

from classical.monoalphabetic import (
    encrypt_monoalphabetic,
    decrypt_monoalphabetic
)


KEY = "QWERTYUIOPASDFGHJKLZXCVBNM"


class TestMonoalphabeticCipher(unittest.TestCase):

    def test_basic_encryption(self):
        self.assertEqual(
            encrypt_monoalphabetic("HELLO", KEY),
            "ITSSG"
        )

    def test_basic_decryption(self):
        self.assertEqual(
            decrypt_monoalphabetic("ITSSG", KEY),
            "HELLO"
        )

    def test_lowercase(self):
        self.assertEqual(
            encrypt_monoalphabetic("hello", KEY),
            "itssg"
        )

    def test_mixed_case(self):
        self.assertEqual(
            encrypt_monoalphabetic("Hello World", KEY),
            "Itssg Vgksr"
        )

    def test_spaces_and_symbols(self):
        self.assertEqual(
            encrypt_monoalphabetic("Hello World!", KEY),
            "Itssg Vgksr!"
        )

    def test_numbers(self):
        self.assertEqual(
            encrypt_monoalphabetic("Hello123", KEY),
            "Itssg123"
        )

    def test_empty_message(self):
        self.assertEqual(
            encrypt_monoalphabetic("", KEY),
            ""
        )

    def test_round_trip(self):
        message = "Hello World! 123"

        encrypted = encrypt_monoalphabetic(message, KEY)
        decrypted = decrypt_monoalphabetic(encrypted, KEY)

        self.assertEqual(decrypted, message)

    def test_key_too_short(self):
        with self.assertRaises(ValueError):
            encrypt_monoalphabetic("HELLO", "ABCDE")

    def test_key_too_long(self):
        with self.assertRaises(ValueError):
            encrypt_monoalphabetic("HELLO", KEY + "A")

    def test_duplicate_letters(self):
        with self.assertRaises(ValueError):
            encrypt_monoalphabetic(
                "HELLO",
                "AAAAAAAAAAAAAAAAAAAAAAAAAA"
            )

    def test_invalid_characters_in_key(self):
        with self.assertRaises(ValueError):
            encrypt_monoalphabetic(
                "HELLO",
                "ABCDEFGHIJKLMNOPQRSTUVWXY1"
            )

    def test_non_string_key(self):
        with self.assertRaises(ValueError):
            encrypt_monoalphabetic("HELLO", 123)

    def test_invalid_key_during_decryption(self):
        with self.assertRaises(ValueError):
            decrypt_monoalphabetic(
                "ITSSG",
                "AAAAAAAAAAAAAAAAAAAAAAAAAA"
            )


if __name__ == "__main__":
    unittest.main()
