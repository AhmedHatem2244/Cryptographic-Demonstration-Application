
import unittest

from modern.totp import generate_totp, verify_totp


class TestTOTP(unittest.TestCase):

    def setUp(self):
        self.secret = b"12345678901234567890"

    def test_generate_totp(self):
        self.assertEqual(
            generate_totp(self.secret, timestamp=59),
            "287082"
        )

    def test_generate_another_totp(self):
        self.assertEqual(
            generate_totp(self.secret, timestamp=89),
            "359152"
        )

    def test_verify_correct_totp(self):
        otp = generate_totp(self.secret, timestamp=59)

        self.assertTrue(
            verify_totp(
                otp,
                self.secret,
                timestamp=59
            )
        )

    def test_verify_wrong_totp(self):
        self.assertFalse(
            verify_totp(
                "123456",
                self.secret,
                timestamp=59
            )
        )

    def test_verify_within_window_totp(self):
        otp = generate_totp(self.secret, timestamp=59)

        self.assertTrue(
            verify_totp(
                otp,
                self.secret,
                window=1,
                timestamp=89
            )
        )

    def test_verify_expired_out_of_window_totp(self):
        otp = generate_totp(self.secret, timestamp=59)

        self.assertFalse(
            verify_totp(
                otp,
                self.secret,
                window=1,
                timestamp=150
            )
        )

    def test_invalid_secret(self):
        with self.assertRaises(ValueError):
            generate_totp(b"", timestamp=59)

    def test_invalid_interval(self):
        with self.assertRaises(ValueError):
            generate_totp(
                self.secret,
                interval=0,
                timestamp=59
            )


if __name__ == "__main__":
    unittest.main()
