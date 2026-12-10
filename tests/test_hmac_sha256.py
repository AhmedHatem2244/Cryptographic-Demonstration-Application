
import unittest

from modern.hmac_sha256 import generate_hmac, verify_hmac


class TestHMACSHA256(unittest.TestCase):

    def setUp(self):
        self.message = "Ahmed"
        self.key = b"secret_key_123"

    def test_generate_hmac(self):
        result = generate_hmac(self.message, self.key)

        self.assertEqual(len(result), 64)

    def test_verify_correct_hmac(self):
        generated = generate_hmac(self.message, self.key)

        self.assertTrue(
            verify_hmac(self.message, self.key, generated)
        )

    def test_verify_wrong_hmac(self):
        self.assertFalse(
            verify_hmac(self.message, self.key, "0" * 64)
        )

    def test_verify_modified_message(self):
        generated = generate_hmac(self.message, self.key)

        self.assertFalse(
            verify_hmac("Mohamed", self.key, generated)
        )

    def test_empty_key(self):
        with self.assertRaises(ValueError):
            generate_hmac(self.message, b"")

    def test_invalid_message(self):
        with self.assertRaises(TypeError):
            generate_hmac(123, self.key)


if __name__ == "__main__":
    unittest.main()
