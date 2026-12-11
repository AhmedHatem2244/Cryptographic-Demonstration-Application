
import unittest

from modern.otp import generate_otp, verify_otp


class TestOTP(unittest.TestCase):

    def test_generate_default_otp(self):
        otp = generate_otp()

        self.assertEqual(len(otp), 6)
        self.assertTrue(otp.isdigit())

    def test_generate_custom_length(self):
        otp = generate_otp(8)

        self.assertEqual(len(otp), 8)
        self.assertTrue(otp.isdigit())

    def test_verify_correct_otp(self):
        otp = generate_otp()

        self.assertTrue(
            verify_otp(otp, otp)
        )

    def test_verify_wrong_otp(self):
        self.assertFalse(
            verify_otp("123456", "654321")
        )

    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            generate_otp(3)

    def test_invalid_length_type(self):
        with self.assertRaises(TypeError):
            generate_otp("6")


if __name__ == "__main__":
    unittest.main()
