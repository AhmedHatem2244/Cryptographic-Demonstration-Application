import unittest

from classical.vigenere import decrypt_vigenere, encrypt_vigenere


class TestVigenereCipher(unittest.TestCase):

    def test_basic_encryption(self):
        self.assertEqual(encrypt_vigenere("HELLO", "KEY"), "RIJVS")

    def test_basic_decryption(self):
        self.assertEqual(decrypt_vigenere("RIJVS", "KEY"), "HELLO")

    def test_second_example_with_spaces(self):
        self.assertEqual(
            encrypt_vigenere("ATTACK AT DAWN", "LEMON"),
            "LXFOPV EF RNHR",
        )
        self.assertEqual(
            decrypt_vigenere("LXFOPV EF RNHR", "LEMON"),
            "ATTACK AT DAWN",
        )

    def test_mixed_case_and_lowercase_key(self):
        self.assertEqual(
            encrypt_vigenere("Attack at dawn!", "lemon"),
            "Lxfopv ef rnhr!",
        )

    def test_numbers_and_symbols_preserved(self):
        self.assertEqual(encrypt_vigenere("Hello 123!", "KEY"), "Rijvs 123!")

    def test_empty_message(self):
        self.assertEqual(encrypt_vigenere("", "KEY"), "")
        self.assertEqual(decrypt_vigenere("", "KEY"), "")

    def test_round_trip(self):
        message = "Security of Information Systems 2026!"
        encrypted = encrypt_vigenere(message, "CRYPTO")
        self.assertEqual(decrypt_vigenere(encrypted, "CRYPTO"), message)

    def test_empty_key(self):
        with self.assertRaises(ValueError):
            encrypt_vigenere("HELLO", "")

    def test_invalid_characters_in_key(self):
        with self.assertRaises(ValueError):
            encrypt_vigenere("HELLO", "KEY123")
        with self.assertRaises(ValueError):
            encrypt_vigenere("HELLO", "KEY ONE")

    def test_non_string_key(self):
        with self.assertRaises(ValueError):
            encrypt_vigenere("HELLO", 123)

    def test_invalid_message_type(self):
        with self.assertRaises(TypeError):
            encrypt_vigenere(123, "KEY")


if __name__ == "__main__":
    unittest.main()
