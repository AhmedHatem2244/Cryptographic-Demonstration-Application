
import unittest

from classical.transposition import (
    encrypt_rail_fence,
    decrypt_rail_fence
)


class TestRailFence(unittest.TestCase):

    def test_first_encryption_example(self):
        result = encrypt_rail_fence(
            "WEAREDISCOVEREDFLEEATONCE", 3
        )

        self.assertEqual(
            result,
            "WECRLTEERDSOEEFEAOCAIVDEN"
        )

    def test_second_encryption_example(self):
        result = encrypt_rail_fence("HELLO WORLD", 3)

        self.assertEqual(result, "HOREL OLLWD")

    def test_decryption(self):
        ciphertext = encrypt_rail_fence(
            "WEAREDISCOVEREDFLEEATONCE", 3
        )

        result = decrypt_rail_fence(ciphertext, 3)

        self.assertEqual(
            result,
            "WEAREDISCOVEREDFLEEATONCE"
        )

    def test_preserve_spaces_and_symbols(self):
        message = "Ahmed 34d43#9A"

        ciphertext = encrypt_rail_fence(message, 3)
        result = decrypt_rail_fence(ciphertext, 3)

        self.assertEqual(result, message)

    def test_invalid_key(self):
        with self.assertRaises(ValueError):
            encrypt_rail_fence("HELLO", 1)

    def test_invalid_key_type(self):
        with self.assertRaises(ValueError):
            encrypt_rail_fence("HELLO", "3")

    def test_empty_message(self):
        result = encrypt_rail_fence("", 3)

        self.assertEqual(result, "")


if __name__ == "__main__":
    unittest.main()
