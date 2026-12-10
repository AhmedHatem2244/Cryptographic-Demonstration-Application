
import unittest

from modern.sha256 import hash_message


class TestSHA256(unittest.TestCase):

    def test_hash_message(self):
        result = hash_message("Ahmed")

        self.assertEqual(
            result,
            "41F0DAE57FFF6926FACE689F438EAF398EF9BBFF2719B8F8C348E9EC54B30F8E"
        )

    def test_empty_message(self):
        result = hash_message("")

        self.assertEqual(
            result,
            "E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855"
        )

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            hash_message(123)


if __name__ == "__main__":
    unittest.main()
