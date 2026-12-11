
import unittest
from modern.hotp import generate_hotp, verify_hotp


class TestHOTP(unittest.TestCase):

    def setUp(self):
        self.secret = b"12345678901234567890"

    def test_generate_hotp(self):
        self.assertEqual(
            generate_hotp(self.secret, 0),
            "755224"
        )

    def test_another_counter(self):
        self.assertEqual(
            generate_hotp(self.secret, 1),
            "287082"
        )

    def test_verify_correct_otp(self):
        otp = generate_hotp(self.secret, 0)
        self.assertTrue(
            verify_hotp(otp, self.secret, 0)
        )

    def test_verify_wrong_otp(self):
        self.assertFalse(
            verify_hotp("123456", self.secret, 0)
        )

    def test_invalid_counter(self):
        with self.assertRaises(ValueError):
            generate_hotp(self.secret, -1)

    def test_invalid_secret(self):
        with self.assertRaises(ValueError):
            generate_hotp(b"", 0)


if __name__ == "__main__":
    unittest.main()
